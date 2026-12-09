"""One-off check (2026-12-08): the 28-day 2023-25 test AUC with max_gust_3d as it is now, and
with calm days (no gust reported) counted as 0 m/s before the 3-day max. Reads only; writes nothing.
Mirrors src/models/final_evaluation_threshold_sweep.py (features, label, splits, purge, model).
Run from the repo root."""
import glob
import sys

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, "src/models")
from label_utils import forward_window_label  # noqa: E402

FEATURES_ALL = [
    'Chlorophyll', 'chl_lag1', 'chl_lag2', 'chl_lag3', 'chl_lag4',
    'chl_roll3_mean', 'chl_roll6_mean', 'chl_roll9_mean',
    'chl_roll14_mean', 'chl_roll21_mean', 'chl_trend',
    'chl_anomaly', 'chl_climatology',
    'do_lag1', 'temp_lag1', 'sal_lag1',
    'sal_lag2', 'sal_lag3', 'sal_lag4',
    'sea_water_temperature', 'sea_water_salinity',
    'oxygen_concentration_in_sea_water',
    'month', 'latitude_x', 'longitude_x',
    'nox_lag2', 'dip_lag2', 'dip_change', 'dip_x_month',
    'neighbor_chl3_mean', 'neighbor_chl3_lag1',
    'tidal_gt_anom', 'tidal_msl_anom',
    'percent_saturation',
    'max_gust_3d',
]


def load_percent_saturation():
    frames = [pd.read_csv(f, skiprows=[1], usecols=['station_name', 'time', 'percent_saturation'])
              for f in sorted(glob.glob('data/raw/deep_wq_extra/deep_wq_S_*.csv'))]
    ps = pd.concat(frames, ignore_index=True)
    ps = ps[ps['station_name'].notna()].copy()
    ps['station_name'] = ps['station_name'].astype(str)
    ps['date'] = pd.to_datetime(ps['time'], utc=True).dt.tz_localize(None).dt.normalize()
    ps['percent_saturation'] = pd.to_numeric(ps['percent_saturation'], errors='coerce')
    return (ps.dropna(subset=['percent_saturation'])
              .groupby(['date', 'station_name'], as_index=False)['percent_saturation'].mean())


def _slope(v):
    m = np.isfinite(v)
    return np.polyfit(np.arange(len(v))[m], v[m], 1)[0] if m.sum() >= 2 else np.nan


def base_frame():
    df = pd.read_csv('data/hab_features_tidal_S1.csv')
    df['date'] = pd.to_datetime(df['date'])
    if 'percent_saturation' not in df.columns:
        df['station_name'] = df['station_name'].astype(str)
        df = df.merge(load_percent_saturation(), on=['date', 'station_name'], how='left')
    for n, min_p in [(3, 2), (6, 3), (9, 5), (14, 7), (21, 10)]:
        df[f'chl_roll{n}_mean'] = df.groupby('station_name')['Chlorophyll'].transform(
            lambda x: x.rolling(n, min_periods=min_p).mean())
    df['chl_trend'] = df.groupby('station_name')['Chlorophyll'].transform(
        lambda x: x.rolling(4, min_periods=3).apply(_slope, raw=True))
    df['bloom_28d'] = np.nan
    for _, grp in df.groupby('station_name'):
        df.loc[grp.index, 'bloom_28d'] = forward_window_label(
            grp['date'].values, grp['Chlorophyll'].values > 10.0, 28, unresolved_as_zero=False)
    return df


def evaluate(df, gust, name):
    df = df.drop(columns=[c for c in ('max_gust_3d',) if c in df.columns]).merge(
        gust[['date', 'max_gust_3d']], on='date', how='left')
    feats = [f for f in FEATURES_ALL if f in df.columns]
    H = pd.Timedelta(days=28)
    train = df[df['date'] <= pd.Timestamp('2020-01-01') - H].dropna(subset=['bloom_28d'])
    val = df[(df['date'].dt.year >= 2020) & (df['date'] <= pd.Timestamp('2023-01-01') - H)].dropna(subset=['bloom_28d'])
    test = df[df['date'].dt.year >= 2023].dropna(subset=['bloom_28d'])
    med = train[feats].median()
    sc = StandardScaler().fit(train[feats].fillna(med))
    lr = LogisticRegression(class_weight='balanced', C=0.05, max_iter=1000, random_state=42)
    lr.fit(sc.transform(train[feats].fillna(med)), train['bloom_28d'])
    pv = lr.predict_proba(sc.transform(val[feats].fillna(med)))[:, 1]
    pt = lr.predict_proba(sc.transform(test[feats].fillna(med)))[:, 1]
    yt = test['bloom_28d'].to_numpy()
    print(f"\n{name}")
    print(f"  features {len(feats)} | train {len(train):,} | val {len(val):,} | test {len(test):,} rows, "
          f"{int(yt.sum())} events")
    print(f"  max_gust_3d missing: train {train['max_gust_3d'].isna().mean():.1%}  "
          f"test {test['max_gust_3d'].isna().mean():.1%} | train median {med['max_gust_3d']:.2f} m/s")
    print(f"  val AUC 2020-22: {roc_auc_score(val['bloom_28d'], pv):.4f}")
    print(f"  TEST AUC 2023-25: {roc_auc_score(yt, pt):.4f}")
    for yr in (2023, 2024, 2025):
        m = (test['date'].dt.year == yr).to_numpy()
        print(f"    {yr}: AUC {roc_auc_score(yt[m], pt[m]):.3f}  ({int(yt[m].sum())} events, {int(m.sum())} rows)")
    # station-clustered bootstrap, as a rough interval (2000 draws, seed 42)
    rng = np.random.default_rng(42)
    st = test['station_name'].astype(str).to_numpy()
    idx = {s: np.flatnonzero(st == s) for s in np.unique(st)}
    names, aucs = list(idx), []
    for _ in range(2000):
        pick = np.concatenate([idx[s] for s in rng.choice(names, len(names))])
        if 0 < yt[pick].sum() < len(pick):
            aucs.append(roc_auc_score(yt[pick], pt[pick]))
    print(f"    station-bootstrap 95%: [{np.percentile(aucs, 2.5):.3f}, {np.percentile(aucs, 97.5):.3f}]")
    return pt, test


gust = pd.read_csv('data/gust_features_daily.csv')
gust['date'] = pd.to_datetime(gust['date'])
full = pd.date_range(gust['date'].min(), gust['date'].max())
print(f"gust file: {len(gust):,} days, {gust['date'].min().date()} to {gust['date'].max().date()}, "
      f"{len(full) - gust['date'].nunique()} calendar days absent")
print(f"  days with no gust reported: {gust['max_gust_ms'].isna().mean():.1%} "
      f"(Jun-Sep {gust[gust['date'].dt.month.isin([6, 7, 8, 9])]['max_gust_ms'].isna().mean():.1%})")
# the stored column must equal the builder's rule, or this comparison is not like for like
again = gust['max_gust_ms'].rolling(3, min_periods=2).max()
print(f"  stored max_gust_3d equals rolling(3, min_periods=2).max(): "
      f"{bool(np.allclose(again, gust['max_gust_3d'], equal_nan=True))}")

# calm = 0: a day that is in the file (the airports reported) but has no gust value counts as 0 m/s
calm = gust.copy()
calm['max_gust_ms'] = calm['max_gust_ms'].fillna(0.0)
calm['max_gust_3d'] = calm['max_gust_ms'].rolling(3, min_periods=2).max()

df = base_frame()
p0, t0 = evaluate(df, gust, "AS REPORTED: calm days missing, filled with the training median")
p1, t1 = evaluate(df, calm, "CALM = 0: days with no gust count as 0 m/s before the 3-day max")
print(f"\nSpearman correlation of the two sets of test scores: "
      f"{pd.Series(p0).corr(pd.Series(p1), method='spearman'):.4f}")
