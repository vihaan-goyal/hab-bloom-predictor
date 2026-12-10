/*
  buoy_esp32.ino -- autonomous water-quality buoy that runs the Narragansett bloom forecast ON THE CHIP
  ===================================================================================================
  Model: the fork's release model v2 (300 boosted trees, 23 features, bloom_model.h), forecast
         P(daily-mean chl > 10 ug/L within 7 days); ALERT if p >= BLOOM_THRESHOLD (0.45).
  Features: features.h, built from a rolling daily history exactly as the fork's training code
         (lags/rolling means over daily ROWS, min_periods max(2, w/3), chl_trend, chl_anomaly, month).

  Boot: SELF-TEST (selftest.h): model vs Python on 8 real rows, feature code vs the fork's columns on
        29 real days, PSS-78 reference values. Then "READY".

  DEMO / REPLAY mode (default: no sensors enabled). Serial Monitor at 115200, line ending "Newline":
      day <yyyy-mm-dd> <chl> <temp> <sal> <do> [clim]   one DAILY MEAN row (nan = missing);
                    optional 6th value = that day's chl_climatology (the replay tool sends the fork's)
      vec <23 numbers>   score a raw feature vector (BLOOM_FEATURES order, nan allowed)
      status   reset (clears the daily history; `reset yes` if the board holds real data)
      selftest   hist (print the stored days)
      Typed `day` lines live in memory only and are DRY (relays off) unless `dry off`; a board that
      holds sensor days refuses them (use `demo`, or `reset yes` first).
      site <name>   name used in bulletins (e.g. Newport-Harbor), kept in NVS
      demo [<s>] [nopush]   replay the real station-season in demo_season.h by itself, one day every <s>
                    seconds (default 2), through the same code as live days: forecast, treatment loop,
                    bulletins (marked DEMO; pushed to the phone unless `nopush`). DRY: the relays stay
                    off unless `dry off` was sent. Refused while a real episode is ON. Sampling waits,
                    nothing is saved, and the real history and loop state come back at the end.  demo off
      clim <month> <value>   per-site chl climatology for that month, kept in NVS (nan clears it)
      clim     show the table              climclear   erase it
      help
    Each scored day prints   F <date> chl=.. chl_lag1=.. ... month=..
                             P <date> p=0.123456 ALERT|idle n=<days in history>
    and, when something changes, a harbor bulletin   MSG <title> | <text>
      Bloom WARNING (alert turns on), All clear (turns off), Bloom detected (chl crosses 10),
      Buoy check needed (a sensor day was dropped). Demo days print them; sensor days also push them.

  SENSOR mode (set any USE_ flag below to 1; needs the libraries named next to it):
      samples every 15 min, keeps daily means, closes a day at local midnight; a day with fewer than
      `minread` chl readings (default MIN_READINGS = 48, like training) is dropped; the last 30 days
      and all calibration live in NVS (Preferences), so a reboot keeps them. A chl reading that failed
      (sensor silent on I2C, saturated) or is negative is left out of the day and counted (REJECT line).
      TANK MODE (`tank on`, saved; default off = the buoy behaviour above, unchanged). For a sensing head
      that is carried from tank to tank on the bench (2026-12-08):
        - the board takes NO readings by itself, and nothing closes a day at midnight;
        - `take` reads the tank now (TAKE_READS = 5 quick reads, averaged), stores the mean as TODAY's
          value, scores it and steps the treatment loop at once. The log says `readings=1 quick=5`.
          `minread` is not used: one `take` is the day (owner's rule, 2026-12-08).
        - one `take` per calendar day. A second one is refused and changes nothing; there is no redo.
        - nothing is stored if any quick read failed, saturated or was negative, if the calibration
          (`blank`, `chlk`) is missing, or if the clock is not trustworthy (send `date` first).
      tank on|off   `tank` alone shows it.     take   (tank mode only)
      read     one sample line, not stored (use it to check the head before `take`)
      date <yyyy-mm-dd> <hh:mm>   set the clock (no Wi-Fi). With a DS3231 clock module (USE_DS3231 1, I2C
               0x68, VCC on 3V3) the date is also saved to the module, and every boot reads it back, so a
               power cut no longer needs `date`.     rtc   shows the module's time next to the board's
      blank    fluorometer: plain seawater = zero chl      chlk <k>   ug/L per count (sonde-equivalent)
      gain auto      TSL2591 gain chosen each sample from the LED-off light (AUTO_GAIN 1, the default)
      gain l|m|h|x   lock one gain (saved). fl is always in gain-x counts; `gain` alone shows the gain
      S lines with the TSL2591 add   fl_raw=<counts at that gain> gain=l|m|h|x sat=0|1   (sat=1: fl=nan)
      cal686 / cal918   pH probe in pH 6.86 / 9.18 buffer        cal   calclear
  Web page (USE_WIFI 1): the buoy serves its own read-only page with the latest readings, forecast,
      treatment and relay state. Join its open hotspot "HAB-buoy" and open http://192.168.10.1, or, once
      it has joined your Wi-Fi, open the address `ip` prints.   ap on|off   hotspot (kept in NVS)   ip
  Wi-Fi alerts (USE_WIFI 1): wifi <ssid>   wifipass <password>   ntfy <topic>   ntfytest
      Stored in NVS, never in this file. Every bulletin from a sensor day posts to ntfy.sh/<topic>.

  Treatment loop (loop_control.h, the Uno alerter's rules; checked on the PC by check_loop_port.py):
      x <days>   cok <ug/L>   ton <p>   mode F|R|H   warm <mean chl>   floor <frac>   maxon <days>
      Each needs a number in its range (x 1-30, cok 0.01-1000, ton 0.01-1, floor 0-1, maxon 0-365,
      warm above 0 or nan); anything else is refused and nothing changes.
      pulse <s>  dosing-pump mode: the relay runs <s> seconds (0-300) at START and at each check day that
                 continues the episode. 0 (default) = relay held ON for the whole episode (air pump).
                 A timer ends the pulse on time even while the board is busy with Wi-Fi or a reading.
      skip       skip the next pulse
      stop       MANUAL SAFETY STOP: both relays OFF at once (a running pulse is cut and logged). It is
                 remembered over a reboot and is not lost when the tank is idle. A running episode is
                 ended by the loop's own safety stop at the next scored day; no new episode starts until
      arm        clears the stop. (`reset` does not.)
      polarity low|high   which pin level means relay ON (saved; `polarity` alone shows it; RLY-2: low)
      relaytest  bench check: relay 1 ON for 1 s, then relay 2 ON for 1 s. Only on this command
      dry on|off typed `day` lines and `demo` never switch the relays (dry on, the default at EVERY boot);
                 `dry off` lets them. Days measured by the sensors always switch the relays.
      minread <n>  chlorophyll readings a day needs to be stored and scored (saved; default 48, the
                 training rule; the bench tanks use 1). Every stored day logs its reading count.
      out one|air|pulse|both   which relay channel does what (kept in NVS; `out` alone shows it):
                 one   (default) the single relay on GPIO 26, held or pulsed as `pulse` says, as before
                 air   relay 1 (GPIO 26, air valve) held ON for the whole episode; relay 2 never runs
                 pulse relay 2 (GPIO 27, dosing pump) runs each `pulse <s>` run; relay 1 stays off
                 both  relay 1 held ON for the episode AND relay 2 runs each pulse (the automatic tank)
                 The ON/OFF rules are the same in every setting; only the outputs differ.
      loop       show the loop settings and state (also part of `status`)
    Each scored day also prints   L <date> -> START|ON|OFF|OFF_FLOOR|STOP_MAX_ON|idle next_check=.. episodes=..
                                  readings=<n>|typed|demo   (a `take` adds quick=<n>)
                                  and, when they apply:  DRY(..) STOPPED(..) HELD(..) WARN(..)
    Settings are kept in NVS; the loop state too in SENSOR mode. `reset` clears the state.
    Not ported: the Uno's two-pump dosing module (USE_DOSER) and its temperature alarm.

  Outputs: onboard LED (GPIO 2) ON while the latest forecast is ALERT; relay 1 (GPIO 26) and relay 2
  (GPIO 27) follow the treatment loop as `out` says. Both relays are switched OFF first thing at boot
  (after reading the saved polarity), and the boot log says which pin level means ON.
  Wiring and a walkthrough: hardware/buoy_esp32/README.md.
*/
#include <Arduino.h>
#include <Preferences.h>
#include <time.h>
#include <sys/time.h>
#include <Ticker.h>              // one-shot timer that ends a pump pulse even while loop() is busy (esp32 core)
#include "driver/gpio.h"         // gpio_set_level: sets a relay pin's level before it becomes an output

// declared before any function: the Arduino builder puts its auto-prototypes here
enum Notify { N_SILENT = 0, N_SERIAL = 1, N_PUSH = 2 };   // bulletins: restore / demo day / live sensor day

#define ST_PRINTF(...) Serial.printf(__VA_ARGS__)
#include "selftest.h"            // pulls in bloom_model.h, features.h, pss78.h, test_vectors.h
#include "loop_control.h"        // the treatment ON/OFF rules (ported from the Uno alerter)
#include "demo_season.h"         // one real station-season for `demo` (make_demo_season.py)

// ---- sensors: set to 1 once the part is wired (Arduino IDE -> Library Manager for the library)
#ifndef USE_DS18B20
#define USE_DS18B20 0   // water temperature, GPIO 4     needs OneWire + DallasTemperature
#endif
#ifndef USE_TSL2591
#define USE_TSL2591 1   // chlorophyll fluorometer, I2C  needs Adafruit TSL2591 Library + Adafruit Unified Sensor
#endif
#ifndef AUTO_GAIN
#define AUTO_GAIN 1     // fluorometer: pick the TSL2591 gain each sample from the LED-off light (`gain auto`);
#endif                  // 0 = the gain stays where `gain l|m|h|x` puts it, as before
#ifndef USE_EZO_EC
#define USE_EZO_EC 0    // Atlas EZO-EC conductivity, I2C 0x64 -> salinity (PSS-78). Wire only, no library
#endif
#ifndef USE_PH
#define USE_PH 0        // analog pH module on GPIO 34 (logged only; pH is not a model feature)
#endif
#ifndef USE_WIFI
#define USE_WIFI 0      // ntfy.sh push alerts + NTP clock. Core libraries only
#endif
#ifndef USE_LCD
#define USE_LCD 0       // 16x2 character LCD with an I2C backpack (PCF8574), on SDA/SCL. No library
#endif
#ifndef USE_DS3231
#define USE_DS3231 1    // DS3231 clock module with a coin cell, I2C 0x68, on SDA/SCL: keeps the date through a
#endif                  // power cut. Wire only, no library. A missing module is reported; the board works without it
#define SENSOR_MODE (USE_DS18B20 || USE_TSL2591 || USE_EZO_EC || USE_PH)
#define RTC_ON (USE_DS3231 && SENSOR_MODE)   // the clock is only used when the board samples

#if USE_DS18B20
#include <OneWire.h>
#include <DallasTemperature.h>
#endif
#if USE_TSL2591 || USE_EZO_EC || USE_LCD || RTC_ON
#include <Wire.h>
#endif
#if USE_TSL2591
#include <Adafruit_Sensor.h>
#include <Adafruit_TSL2591.h>
#endif
#if USE_WIFI
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>
#include <WebServer.h>
#endif

// ---- pins (ESP32 Dev Module)
const int PIN_LED = 2;          // onboard blue LED
const int PIN_RELAY = 26;       // relay channel 1: the single relay (`out one`), or the air valve
const int PIN_RELAY2 = 27;      // relay channel 2: the dosing pump (`out pulse` / `out both`). GPIO 27 is next
                                // to 26 on the board, is not a strapping pin, and can be an output
const int PIN_TEMP = 4;         // DS18B20 data, 4.7 kOhm pull-up to 3.3 V
const int PIN_FLUOR_LED = 25;   // fluorometer's blue excitation LED (through a transistor)
const int PIN_PH = 34;          // ADC1 (ADC2 pins stop working while Wi-Fi is on)
const int PIN_SDA = 21, PIN_SCL = 22;
const uint8_t EZO_ADDR = 0x64;
// Relay polarity is a SAVED SETTING since 2026-12-08: `polarity low|high` (NVS "rlow"), for BOTH relay pins.
//   low  = the relay is ON when its pin is LOW  (most opto-isolated modules; ProtoSupplies RLY-2: low)
//   high = the relay is ON when its pin is HIGH
// Wrong value = relays ON when they should be off. The boot log states which one is in use; check it
// with `relaytest` (README "Relay bench check") before the 12 V side is connected.
const bool RELAY_ACTIVE_LOW_DEFAULT = false;   // used only until `polarity` has been sent once
bool relayActiveLow = RELAY_ACTIVE_LOW_DEFAULT;
const uint16_t PULSE_MAX_S = 300;     // longest pump pulse `pulse <s>` accepts (5 min); a typing slip cannot run it for hours
const unsigned long SAMPLE_MS = 15UL * 60UL * 1000UL;
const char *BUOY_TZ = "EST5EDT,M3.2.0,M11.1.0";   // days close at local midnight (Narragansett / LIS)

// ---- state
Preferences prefs;               // NVS namespace "buoy"
History hist;
float climTable[13];             // [1..12] chl climatology per month, NAN = unknown
bool alertOn = false, relayOn = false;
bool relay2On = false;           // relay channel 2 (GPIO 27, dosing pump); relayOn is channel 1 (GPIO 26)
char outMode = 'O';              // `out`: 'O' one relay (as before), 'A' air, 'P' pulse, 'B' both (NVS "omode")
float lastP = NAN;
int32_t lastDate = 0;
int selftestFails = -1;
LoopCfg lc;                      // treatment-loop settings (NVS "lcfg")
LoopState ls;                    // treatment-loop state (NVS "lstate", SENSOR mode only)
volatile bool pumpOn = false;    // pulse mode: the timed pump run is in progress (the pump timer clears it)
unsigned long pumpStartMs = 0;
Ticker pumpTimer;                // ends the pulse on time even if loop() is stuck in a Wi-Fi call or a reading
volatile bool pumpEnded = false; // set by the timer; loop() prints "PUMP off"
portMUX_TYPE outMux = portMUX_INITIALIZER_UNLOCKED;   // relay decisions and pin writes happen in one step
// ---- safety state added 2026-12-08
bool stopLatched = false;        // `stop`: both relays OFF and no new episode until `arm` (NVS "stopped")
bool typedSession = false;       // the history and loop state in RAM come from typed `day` lines (never saved)
bool dryTyped = true;            // typed days and `demo` leave the relays off unless `dry off` (not saved)
uint16_t minReadings = MIN_READINGS;   // chl readings a day needs to be stored: `minread <n>` (NVS "minread")
int dayReadings = -1;            // readings behind the day being scored; -1 = a typed or demo day
bool clockRestored = false;      // the clock came from the last saved time after a restart: it may be late
bool rtcFound = false;           // a DS3231 clock module answered at 0x68 (USE_DS3231)
bool rtcTimeOk = false;          // and its time is trusted: set by `date`, oscillator never stopped since
// ---- tank mode added 2026-12-08: a head carried between bench tanks; one `take` is the day's value
bool tankMode = false;           // `tank on|off` (NVS "tank"); off = the buoy samples by itself, as before
const int TAKE_READS = 5;        // quick reads that one `take` averages (a few seconds in all)
int takeQuick = 0;               // quick reads behind the `take` being scored; 0 = this day is not a take
int32_t takeDate = 0;            // yyyymmdd of the last `take` (NVS "takeday"); 0 = none
// ---- demo: replays the real season in demo_season.h through the normal code path (`demo`)
bool demoOn = false, demoPush = true;
int demoIdx = 0;
unsigned long demoStepMs = 2000, demoLastMs = 0;
const float BLOOM_CHL = 10.0f;   // ug/L, the training label's bloom level
String siteName = "buoy";        // used in bulletins (`site`)

struct Cal { uint32_t magic; float blank, chlK, v686, v918; char gain; };
const uint32_t CAL_MAGIC = 0xB0A70001;
Cal cal = {CAL_MAGIC, NAN, NAN, NAN, NAN, 'm'};

// daily accumulator (sensor mode): sums of the 15-min readings of the current local day
// nBad = chlorophyll readings left out of the day (sensor did not answer, saturated, negative)
struct Acc { int32_t date; double sChl, sTemp, sSal, sPh; uint16_t nChl, nTemp, nSal, nPh, nBad; };
Acc acc;
struct Sample { float temp, cond, sal, ph, phV, fl, chl, flRaw; char gain; bool sat, fail; };   // one 15-min reading (NAN = sensor off)
struct FlRead { float fl, raw; char gain; bool sat, fail; };   // fl in gain-x counts; raw at `gain`; sat = saturated; fail = sensor did not answer

#if USE_DS18B20
OneWire oneWire(PIN_TEMP);
DallasTemperature ds(&oneWire);
#endif
#if USE_TSL2591
Adafruit_TSL2591 tsl = Adafruit_TSL2591(2591);
bool tslOk = false;
/* ---- gain ranging. GAIN_X = gain relative to LOW, the Adafruit library's values (Adafruit_TSL2591.h enum
   comments and calculateLux(): 1, 25, 428, 9876). They are NOMINAL: the ams datasheet quotes a part-to-part
   spread, so check once on the bench: read one spinach/dye sample with `gain x`, then `gain h`;
   fl_raw(x) / fl_raw(h) should be 9876/428 = 23.1 (and h/m 17.1). If not, put the measured ratio here.
   fl is always reported in gain-x counts at 200 ms (the scale of the bench `blank` and `chlk`):
   fl = fl_raw * 9876 / GAIN_X[gain] * 200 ms / integration. At gain x and 200 ms, fl = fl_raw exactly. */
const char GAIN_CH[4] = {'l', 'm', 'h', 'x'};
const float GAIN_X[4] = {1.0f, 25.0f, 428.0f, 9876.0f};
const tsl2591Gain_t GAIN_REG[4] = {TSL2591_GAIN_LOW, TSL2591_GAIN_MED, TSL2591_GAIN_HIGH, TSL2591_GAIN_MAX};
// Hysteresis: step DOWN when the brightest channel with the LED off passes 70% of full scale; step UP only if
// the next gain is predicted to stay under 30% (LED light of the last sample included). With gain steps of
// 17-25x the light must change ~2.3x or more between a step down and the next step up, so it cannot flip-flop.
const float AG_DOWN = 0.70f, AG_UP = 0.30f;
int gainIdx = 3;                 // current hardware gain (index into GAIN_CH)
bool autoGain = AUTO_GAIN;       // runtime: `gain auto` / `gain l|m|h|x` (kept in NVS "gauto")
float flLedEq = 0;               // last LED-on minus off, gain-x counts: headroom the LED needs at a higher gain
#endif
#if USE_WIFI
String wifiSsid, wifiPass, ntfyTopic;
// ---- the buoy's own web page: http://192.168.10.1 on its hotspot, or its address on your Wi-Fi
const char *AP_NAME = "HAB-buoy";      // open hotspot; the page is read-only
bool apOn = true;                      // `ap on|off`, kept in NVS
WebServer web(80);
// Not 192.168.4.x (the ESP32 default): many home routers use that range, and the clash stops the board
// reaching the internet (ntfy returned -1 on such a network, 2026-10-10).
void startHotspot() {
  WiFi.softAPConfig(IPAddress(192, 168, 10, 1), IPAddress(192, 168, 10, 1), IPAddress(255, 255, 255, 0));
  WiFi.softAP(AP_NAME);
}
struct WebSample { uint32_t t; float temp, phV, ph, fl, chl; };
const int WEB_KEEP = 120;
WebSample webBuf[WEB_KEEP];
int webN = 0, webHead = 0;             // webHead = slot of the next sample
#endif

// ------------------------------------------------------------------ helpers
/* Strict number parsing (2026-12-08). The whole word must be a number inside [lo, hi]; anything else is
   refused and the caller changes nothing. Before this, `ton abc` became 0 and started treatment. */
bool numArg(const char *s, float lo, float hi, float &out) {
  if (s == NULL || *s == '\0') return false;
  char *end;
  float v = strtof(s, &end);
  if (end == s || *end != '\0' || !isfinite(v) || v < lo || v > hi) return false;
  out = v;
  return true;
}

bool intArg(const char *s, long lo, long hi, long &out) {
  if (s == NULL || *s == '\0') return false;
  char *end;
  long v = strtol(s, &end, 10);
  if (end == s || *end != '\0' || v < lo || v > hi) return false;
  out = v;
  return true;
}

/* a data value: `nan`, `-` or nothing = missing (NAN, accepted); otherwise it must be a plain number */
bool dataVal(const char *s, float &out) {
  out = NAN;
  if (s == NULL || s[0] == '\0' || !strcmp(s, "-") || !strcasecmp(s, "nan")) return true;
  return numArg(s, -1e6f, 1e6f, out);
}

void printDate(int32_t d) { Serial.printf("%04ld-%02ld-%02ld", (long)(d / 10000), (long)(d / 100 % 100), (long)(d % 100)); }

void saveHist() { prefs.putBytes("hist", &hist, sizeof(hist)); }
void saveClim() { prefs.putBytes("clim", climTable, sizeof(climTable)); }
void saveCal()  { prefs.putBytes("cal", &cal, sizeof(cal)); }
void saveAcc()  { prefs.putBytes("acc", &acc, sizeof(acc)); }
void saveLoopCfg() { prefs.putBytes("lcfg", &lc, sizeof(lc)); }

void clearAcc(int32_t date) { memset(&acc, 0, sizeof(acc)); acc.date = date; }

// ------------------------------------------------------------------ alert outputs
/* The relay: held ON for the whole treatment episode (air pump), or, in pulse mode (`pulse <s>`), ON
   only for the timed pump run at START and at each check day that continues the episode.
   `out one` (default): relay 1 does whichever of the two `pulse` selects, and relay 2 stays off.
   `out air|pulse|both`: relay 1 is the air valve (held while treatment is ON) and relay 2 is the dosing
   pump (the timed run); each is used only if the setting names it. The loop rules do not look at `out`. */
/* Three things keep BOTH relays off whatever the loop says (2026-12-08):
     stopLatched     the manual safety stop (`stop`), until `arm`; it survives a reboot
     ls.safetyStop   an episode that `stop` is ending; the loop logs its OFF at the next scored day
     dryNow()        the data in RAM is a demo or typed `day` lines, and `dry off` has not been sent */
bool sandbox() { return demoOn || typedSession; }      // data that is never saved to NVS
bool dryNow() { return sandbox() && dryTyped; }
bool outputsBlocked() { return stopLatched || ls.safetyStop || dryNow(); }
const char *outputsName() { return stopLatched ? "STOPPED" : ls.safetyStop ? "STOPPING" : dryNow() ? "DRY" : "LIVE"; }

bool relayWanted() {
  if (outputsBlocked()) return false;
  if (outMode == 'O') return lc.pulseSec > 0 ? (ls.on && pumpOn) : ls.on;
  return (outMode == 'A' || outMode == 'B') && ls.on;
}
bool relay2Wanted() { return !outputsBlocked() && (outMode == 'P' || outMode == 'B') && ls.on && pumpOn; }
const char *outName() { return outMode == 'A' ? "air" : outMode == 'P' ? "pulse" : outMode == 'B' ? "both" : "one"; }

int relayLevel(bool on) { return (on != relayActiveLow) ? HIGH : LOW; }   // the pin level that means ON or OFF

/* Decide both relays and write the pins in one step. The pump timer runs in another task and may fire at
   any moment, so the decision and the write are done together under a lock. */
void writeRelays() {
  portENTER_CRITICAL(&outMux);
  relayOn = relayWanted();
  relay2On = relay2Wanted();
  digitalWrite(PIN_RELAY, relayLevel(relayOn));
  digitalWrite(PIN_RELAY2, relayLevel(relay2On));
  portEXIT_CRITICAL(&outMux);
}

void setOutputs() {
  digitalWrite(PIN_LED, alertOn ? HIGH : LOW);
  writeRelays();
}

/* ---- the timed pump pulse. It is ended by a one-shot timer (Ticker, the esp_timer task), not by loop():
   loop() can sit in a Wi-Fi call (up to about 15 s to join plus the HTTPS post) or in a fluorometer
   reading (up to about 16 s), and the pump used to stay on until it came back. With the timer the pulse
   ends within a few milliseconds of `pulse <s>`. loop() keeps its own check as a backup. */
void pumpTimerFire() {
  pumpOn = false;
  writeRelays();
  pumpEnded = true;
}

void startPulse() {
  pumpOn = true;
  pumpEnded = false;
  pumpStartMs = millis();
  pumpTimer.once_ms((uint32_t)lc.pulseSec * 1000UL, pumpTimerFire);
}

/* end a pulse early and say so (stop, reset, a changed setting, the end of the episode) */
void cutPulse(const char *why) {
  pumpTimer.detach();
  if (pumpOn) Serial.printf("PUMP off: pulse CUT after %.1f s of %u s (%s)\n", (millis() - pumpStartMs) / 1000.0, lc.pulseSec, why);
  pumpOn = false;
  pumpEnded = false;
}

void saveLoopState() {
#if SENSOR_MODE
  if (!sandbox()) prefs.putBytes("lstate", &ls, sizeof(ls));   // demo and typed days never touch the stored state
#endif
}

/* controlHook -- the ONE place that decides the relay from a scored day: the treatment-loop rules of
   loop_control.h (START at p >= T_on; recheck every X days; OFF only if p < 0.8 T_on AND chl < C_ok AND
   chl not rising; STOP after MAX_ON days; floor rule; rule and handover triggers). Called once per scored
   day. date = yyyymmdd (0 for `vec`, which leaves the loop alone), p = forecast, chl = that day's mean.
   A day with no chlorophyll row never gets here (training drops it), so a missed check day is simply
   evaluated on the next stored day; the Uno's "check again tomorrow" case cannot arise. */
bool controlHook(int32_t date, float p, float chl, bool alert) {
  (void)alert;
  if (demoOn && demoIdx < DEMO_WARMUP) return false;   // demo warm-up rows only fill the model's window
  if (date == 0) return relayWanted();
  int32_t day = loop_day_number(date);
  if (day <= ls.histDay) return relayWanted();     // the same day again (replaced row, or a restore at boot)
  bool was = ls.on;
  LoopState before = ls;
  LoopOut o = loop_step(lc, ls, day, p, chl);
  /* Manual stop still latched and the rules would START today: no episode starts. Everything the step
     changed is put back except the chlorophyll history, so the day is still remembered. The loop rules
     are untouched (loop_control.h); this is the `stop` / `arm` layer on top of them. */
  bool held = false;
  if (stopLatched && o.started) {
    LoopState stepped = ls;
    ls = before;
    ls.histDay = stepped.histDay;
    memcpy(ls.chlHist, stepped.chlHist, sizeof(ls.chlHist));
    ls.warn = ls.safetyStop = false;
    o.started = o.dose = o.skipped = false;
    held = true;
  }
  if (!ls.on) cutPulse("treatment ended");
  bool dose = o.dose && outMode != 'A';            // `out air`: no pump, so no timed run
  if (dose && !o.skipped && !outputsBlocked()) startPulse();
  Serial.print("L "); printDate(date);
  Serial.printf(" -> %s", loop_label(ls, o, was));
  if (ls.on) { Serial.print(" next_check="); printDate(loop_date_of(ls.checkDay)); }
  Serial.printf(" episodes=%ld", (long)ls.episodes);
  if (dose) { if (o.skipped) Serial.print(" pulse=skipped"); else Serial.printf(" pulse=%us", lc.pulseSec); }
  if (outMode != 'O') Serial.printf(" out=%s relay=%s relay2=%s", outName(), relayWanted() ? "ON" : "off", relay2Wanted() ? "ON" : "off");
  // how many chlorophyll readings made this day's value (owner's rule 2026-12-08: always in the log)
  if (dayReadings >= 0) Serial.printf(" readings=%d", dayReadings);
  else Serial.print(demoOn ? " readings=demo" : " readings=typed");
  if (takeQuick > 0) Serial.printf(" quick=%d", takeQuick);   // a `take`: 1 reading = the mean of this many quick reads
  if (ls.warn) Serial.print(" WARN(safety stop)");
  if (held) Serial.print(" HELD(stop is latched: this START was ignored; send `arm`)");
  else if (stopLatched) Serial.print(" STOPPED(relays off until `arm`)");
  if (dryNow()) Serial.print(" DRY(relays off)");
  if (o.started && isnan(lc.warmMean)) Serial.print(" WARN(no warm value: floor stop and backup rule are off)");
  Serial.println();
  saveLoopState();
  return relayWanted();
}

/* Boot: make a relay pin an output that is already at its OFF level, so the valve and the pump do not
   twitch on reset. The level is set first (gpio_set_level works while the pin is still an input; the
   esp32 core 3.x digitalWrite does not), then the pin becomes an output, then OFF is written again. */
void relayPinOff(int pin) {
  const int off = relayLevel(false);
  gpio_set_level((gpio_num_t)pin, off);
  pinMode(pin, OUTPUT);
  digitalWrite(pin, off);
}

#if USE_WIFI
bool wifiUp(unsigned long waitMs = 15000) {
  if (WiFi.status() == WL_CONNECTED) return true;
  if (wifiSsid.length() == 0) return false;
  WiFi.mode(apOn ? WIFI_AP_STA : WIFI_STA);     // keep the hotspot up while joining
  WiFi.begin(wifiSsid.c_str(), wifiPass.c_str());
  unsigned long t0 = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - t0 < waitMs) delay(250);
  bool ok = WiFi.status() == WL_CONNECTED;
  if (ok) { configTzTime(BUOY_TZ, "pool.ntp.org", "time.nist.gov"); clockRestored = false; }   // keeps the clock right
  else Serial.println("wifi: not connected");
  return ok;
}

bool ntfySend(const char *title, const String &msg) {
  if (ntfyTopic.length() == 0) { Serial.println("ntfy: no topic (send `ntfy <topic>`)"); return false; }
  if (!wifiUp()) return false;
  WiFiClientSecure client;
  client.setInsecure();          // no certificate pinning: fine for a public alert topic, not for secrets
  HTTPClient http;
  http.begin(client, String("https://ntfy.sh/") + ntfyTopic);
  http.addHeader("Title", title);
  http.addHeader("Priority", "high");
  http.addHeader("Tags", "ocean,warning");
  int code = http.POST(msg);
  http.end();
  Serial.printf("ntfy: HTTP %d\n", code);
  return code >= 200 && code < 300;
}
#endif

/* ---- harbor early-warning bulletins
   At harbor scale the device cannot treat the water; the warning IS the product. Each bulletin is
   printed as   MSG <title> | <body>   (so a replay shows it with no Wi-Fi) and, in SENSOR mode with
   USE_WIFI, posted to ntfy. Walk-forward record 2015-2023 at 0.45 (fork notes/HARBOR_WARNING_PREREG.md):
   86% of bloom onsets warned 1-7 days ahead, median 1 false warning per site per season. */
void bulletin(Notify mode, const char *title, const String &body) {
  if (mode == N_SILENT) return;
  String t = title, b = body;
  if (demoOn) {                    // a replayed bulletin must never read as a live one
    t = String("DEMO: ") + title;
    b = String("[Replay of real 2023 data from station " DEMO_STATION ", not a live reading] ") + body;
  }
  Serial.printf("MSG %s | %s\n", t.c_str(), b.c_str());
#if USE_WIFI
  if (mode == N_PUSH) ntfySend(t.c_str(), b);
#endif
}

String dateStr(int32_t d) {
  char s[11];
  snprintf(s, sizeof(s), "%04ld-%02ld-%02ld", (long)(d / 10000), (long)(d / 100 % 100), (long)(d % 100));
  return String(s);
}

/* onset = today's chl > BLOOM_CHL after QUIET_ROWS stored days at or below it (the event definition of the
   harbor-warning test), so a bloom that hovers around the level is announced once, not every dip. */
const int QUIET_ROWS = 5;

void applyForecast(int32_t date, float p, float chl, bool onset, Notify mode) {
  bool was = alertOn;
  alertOn = !isnan(p) && p >= BLOOM_THRESHOLD;
  controlHook(date, p, chl, alertOn);
  setOutputs();                    // decides both relays (relayWanted / relay2Wanted) and writes the pins
  lastP = p;
  if (date == 0) return;           // `vec` rows have no date: no bulletins
  String where = siteName + " " + dateStr(date);
  if (onset) {
    bulletin(mode, "Bloom detected",
             where + ": chlorophyll " + String(chl, 1) + " ug/L is above the bloom level (" +
             String(BLOOM_CHL, 0) + "). Managers: sample for harmful species and toxins now.");
  }
  if (alertOn && !was) {
    bulletin(mode, "Bloom WARNING",
             where + ": bloom likely within " + String(BLOOM_HORIZON_DAYS) + " days (risk " + String(p, 2) +
             ", chl " + String(chl, 1) + " ug/L). Shellfish growers: plan early harvest, hold seed in the "
             "nursery. Hatcheries: switch to stored or filtered intake water. Managers: start phytoplankton "
             "and toxin sampling. Forecast, not a measurement: about 1 false warning per site per season. "
             "An all-clear follows when the risk drops.");
  } else if (!alertOn && was) {
    bulletin(mode, "All clear",
             where + ": bloom risk back below the warning level (risk " + String(p, 2) + ", chl " +
             String(chl, 1) + " ug/L). Normal operations can resume; the buoy keeps watching.");
  }
}

// ------------------------------------------------------------------ scoring
void printFeatures(const char *tag, const float x[F_COUNT]) {
  Serial.print("F "); Serial.print(tag);
  for (int i = 0; i < F_COUNT; i++) Serial.printf(" %s=%.7g", FEAT_NAMES[i], (double)x[i]);
  Serial.println();
}

/* score the newest history row; prints F and P lines */
void scoreLatest(Notify mode) {
  if (hist.n == 0) return;
  float x[F_COUNT];
  build_features(&hist, climTable, x);
  const DayRec &d = hist.r[hist.n - 1];
  char tag[11];
  snprintf(tag, sizeof(tag), "%04ld-%02ld-%02ld", (long)(d.date / 10000), (long)(d.date / 100 % 100), (long)(d.date % 100));
  printFeatures(tag, x);
  float p = bloom_prob(x);
  bool onset = d.chl > BLOOM_CHL && hist.n > QUIET_ROWS;
  for (int k = 2; onset && k <= QUIET_ROWS + 1; k++) onset = hist.r[hist.n - k].chl <= BLOOM_CHL;
  applyForecast(d.date, p, d.chl, onset, mode);
  lastDate = d.date;
  Serial.printf("P %s p=%.6f %s n=%ld\n", tag, (double)p, p >= BLOOM_THRESHOLD ? "ALERT" : "idle", (long)hist.n);
#if USE_LCD
  lcdShow();
#endif
}

/* add one daily row and score it. Returns false if rejected. */
bool addDay(const DayRec &r, Notify mode) {
  char tag[11];
  snprintf(tag, sizeof(tag), "%04ld-%02ld-%02ld", (long)(r.date / 10000), (long)(r.date / 100 % 100), (long)(r.date % 100));
  if (isnan(r.chl)) {            // training never has a row without chl: the day is not a row
    Serial.printf("note %s: chl missing, day skipped (training drops such days)\n", tag);
    Serial.printf("P %s p=nan SKIP n=%ld\n", tag, (long)hist.n);
    return false;
  }
  int32_t prev = hist.n ? hist.r[hist.n - 1].date : 0;
  int res = hist_push(&hist, r);
  if (res < 0) {
    Serial.printf("ERR %s is older than the last day in the history; send `reset` first\n", tag);
    Serial.printf("P %s p=nan SKIP n=%ld\n", tag, (long)hist.n);
    return false;
  }
  if (res == 1) Serial.printf("note %s: replaced the same day\n", tag);
  else if (prev) {
    struct tm a = {}, b = {};
    a.tm_year = prev / 10000 - 1900; a.tm_mon = prev / 100 % 100 - 1; a.tm_mday = prev % 100; a.tm_hour = 12;
    b.tm_year = r.date / 10000 - 1900; b.tm_mon = r.date / 100 % 100 - 1; b.tm_mday = r.date % 100; b.tm_hour = 12;
    long gap = lround(difftime(mktime(&b), mktime(&a)) / 86400.0);
    if (gap > 1) Serial.printf("note %s: %ld-day gap; lags step over it (row-based, as in training)\n", tag, gap);
  }
#if SENSOR_MODE
  if (!sandbox()) saveHist();    // demo and typed days are never saved
#endif
  scoreLatest(mode);
  return true;
}

// ------------------------------------------------------------------ sensors
float tempC = NAN;

void readTemp() {
#if USE_DS18B20
  ds.requestTemperatures();
  float t = ds.getTempCByIndex(0);
  tempC = (t > -100) ? t : NAN;  // -127 = probe not found
#endif
}

#if USE_TSL2591
int gainIndex(char g) { return g == 'l' ? 0 : g == 'h' ? 2 : g == 'x' ? 3 : 1; }   // anything else = MED, as before
void applyGain(int i) { gainIdx = i; tsl.setGain(GAIN_REG[i]); }
float tslMs() { return 100.0f * ((int)tsl.getTiming() + 1); }
// full scale per the TSL2591 datasheet: 37888 counts at 100 ms, 65535 at 200 ms and longer
float tslLimit() { return tsl.getTiming() == TSL2591_INTEGRATIONTIME_100MS ? 37888.0f : 65535.0f; }

/* mean of n readings of channel 0 (full spectrum, the fluorometer signal); peak = brightest of either channel */
float tslRead(int n, uint16_t &peak) {
  float s = 0;
  peak = 0;
  for (int i = 0; i < n; i++) {
    uint32_t v = tsl.getFullLuminosity();
    uint16_t c0 = v & 0xFFFF, c1 = v >> 16;
    s += c0;
    peak = max(peak, max(c0, c1));
  }
  return s / n;
}
#endif

#if USE_TSL2591
/* Is the sensor still on the bus? The Adafruit library (1.4.5) does not report a failed read:
   getFullLuminosity() returns 0 only if begin() fails, and after a good begin() its read16() ignores the
   I2C result and returns the register address in the low byte with whatever was in memory in the high
   byte. A dead sensor would therefore look like a real count, so the bus is asked directly. */
bool tslAnswers() {
  Wire.beginTransmission((uint8_t)TSL2591_ADDR);
  return Wire.endTransmission() == 0;
}
#endif

FlRead readFluor() {
  // Blue LED off, then on: the difference is the chlorophyll glow (ambient light cancels), as alerter_uno.
  // Auto gain: the gain is chosen from the LED-off reading BEFORE the LED goes on, so both halves of one
  // sample use the same gain and integration time.
  FlRead r = {NAN, NAN, '-', false, false};
#if USE_TSL2591
  if (!tslOk || !tslAnswers()) { r.fail = true; Serial.println("fluor: TSL2591 did not answer (I2C): no reading"); return r; }
  const float lim = tslLimit();
  bool noUp = false;               // after a step down, no step back up within the same sample
  for (int tries = 0; tries < 8; tries++) {   // at most 3 steps down + 3 up; 8 is a safety stop
    uint16_t pk;
    digitalWrite(PIN_FLUOR_LED, LOW);
    float dark = tslRead(3, pk);
    if (autoGain) {
      if (pk >= AG_DOWN * lim && gainIdx > 0) { applyGain(gainIdx - 1); noUp = true; continue; }
      if (!noUp && gainIdx < 3) {
        float next = GAIN_X[gainIdx + 1];
        float predicted = pk * next / GAIN_X[gainIdx] + flLedEq * next / GAIN_X[3] * tslMs() / 200.0f;
        if (predicted < AG_UP * lim) { applyGain(gainIdx + 1); continue; }
      }
    }
    r.gain = GAIN_CH[gainIdx];
    if (pk >= lim) { r.sat = true; Serial.println(autoGain ? "fluor: SATURATED at the lowest gain" : "fluor: SATURATED, lower the gain"); return r; }
    digitalWrite(PIN_FLUOR_LED, HIGH);
    delay(20);
    float lit = tslRead(3, pk);
    digitalWrite(PIN_FLUOR_LED, LOW);
    if (pk >= lim) {
      if (autoGain && gainIdx > 0) { applyGain(gainIdx - 1); noUp = true; continue; }   // the LED tipped it over
      r.sat = true;
      Serial.println(autoGain ? "fluor: SATURATED at the lowest gain" : "fluor: SATURATED, lower the gain");
      return r;
    }
    if (!tslAnswers()) {             // it dropped off the bus during the reading: the counts cannot be trusted
      r.fail = true;
      Serial.println("fluor: TSL2591 stopped answering during the reading (I2C): no reading");
      return r;
    }
    r.raw = lit - dark;
    r.fl = r.raw * (GAIN_X[3] / GAIN_X[gainIdx]) * (200.0f / tslMs());
    flLedEq = max(0.0f, r.fl);
    return r;
  }
  r.sat = true;
  Serial.println("fluor: gain did not settle");
#endif
  return r;
}

/* blank + multiplier -> sonde-equivalent ug/L (the scale the model was trained on) */
float chlFromFluor(float f) {
  if (isnan(f) || isnan(cal.blank) || isnan(cal.chlK)) return NAN;
  return (f - cal.blank) * cal.chlK;
}

#if USE_EZO_EC
/* send an ASCII command; returns the reply (empty on error). Atlas EZO I2C protocol: first byte
   1 = success, 2 = syntax error, 254 = still processing, 255 = no data. */
String ezoCmd(const char *cmd, unsigned long waitMs) {
  Wire.beginTransmission(EZO_ADDR);
  Wire.write((const uint8_t *)cmd, strlen(cmd));
  if (Wire.endTransmission() != 0) return String();
  delay(waitMs);
  Wire.requestFrom((int)EZO_ADDR, 32);
  if (!Wire.available() || Wire.read() != 1) { while (Wire.available()) Wire.read(); return String(); }
  String s;
  while (Wire.available()) { char c = Wire.read(); if (c == 0) break; s += c; }
  while (Wire.available()) Wire.read();
  return s;
}
#endif

/* conductivity in mS/cm at the water temperature (NOT compensated to 25 C), NAN if unavailable */
float readCondMScm() {
#if USE_EZO_EC
  String r = ezoCmd("R", 600);   // EC in uS/cm; first field if several outputs are enabled
  if (r.length() == 0) return NAN;
  float us = r.toFloat();
  return us > 0 ? us / 1000.0f : NAN;
#else
  return NAN;
#endif
}

float readPhVolts() {
#if USE_PH
  long s = 0;
  for (int i = 0; i < 40; i++) { s += analogReadMilliVolts(PIN_PH); delay(3); }
  return s / 40.0f / 1000.0f;    // volts at the ESP32 pin (after the 5 V -> 3.3 V divider)
#else
  return NAN;
#endif
}

float phFromVolts(float v) {
  if (isnan(v) || isnan(cal.v686) || isnan(cal.v918) || fabsf(cal.v918 - cal.v686) < 0.01f) return NAN;
  return 6.86f + (v - cal.v686) * (9.18f - 6.86f) / (cal.v918 - cal.v686);
}


Sample takeSample() {
  Sample s;
  readTemp();
  s.temp = tempC;
  s.cond = readCondMScm();
  // PSS-78 needs the real water temperature; without the DS18B20 salinity stays NAN (model fills the median)
  s.sal = (float)pss78_salinity(s.cond, s.temp, 0.0);
  s.phV = readPhVolts();
  s.ph = phFromVolts(s.phV);
  FlRead f = readFluor();
  s.fl = f.fl; s.flRaw = f.raw; s.gain = f.gain; s.sat = f.sat; s.fail = f.fail;
  s.chl = chlFromFluor(s.fl);
  return s;
}

/* Why a chlorophyll reading is left out of the day's mean, or NULL if it is used (or there is none).
   A reading with no calibration (blank / chlk unset) is simply missing, as before; it is not counted. */
const char *chlReject(const Sample &s) {
  if (s.fail) return "the sensor did not answer";
  if (s.sat) return "saturated";
  if (isnan(s.chl)) return NULL;
  if (!isfinite(s.chl)) return "not a finite number";
  if (s.chl < 0) return "negative: below the blank";
  return NULL;
}

void printSample(const Sample &s) {
  Serial.printf("S temp=%.2f cond_mScm=%.3f sal=%.3f ph=%.2f ph_v=%.3f fl=%.1f chl=%.2f",
                s.temp, s.cond, s.sal, s.ph, s.phV, s.fl, s.chl);
#if USE_TSL2591
  // fl = gain-x-equivalent counts (the calibration scale); fl_raw = counts at `gain`; sat=1 -> fl=nan
  Serial.printf(" fl_raw=%.1f gain=%c sat=%d", s.flRaw, s.gain, s.sat ? 1 : 0);
#endif
  Serial.println();
}

// ------------------------------------------------------------------ clock (sensor mode)
bool clockOk() { return time(NULL) > 1600000000; }   // after 2020-09: set by `date` or NTP

int32_t localDate() {
  time_t now = time(NULL);
  struct tm t;
  localtime_r(&now, &t);
  return (t.tm_year + 1900) * 10000 + (t.tm_mon + 1) * 100 + t.tm_mday;
}

#if RTC_ON
/* DS3231 clock module (added 2026-12-09). A coin cell keeps it running while the board has no power, so
   the date survives a power cut and does not have to be typed again (no Wi-Fi on the bench).
   - It holds UTC, in 24-hour form. Only `date` sets it; at boot the board's clock is set FROM it.
   - Its time is trusted only if the module's "oscillator stopped" flag is clear. That flag is set on a new
     module and whenever the coin cell went flat, and `date` clears it. An untrusted module is ignored and
     the board falls back to the last saved time, with the same warning as before.
   - Power it from 3V3, not 5 V (SDA/SCL pull-ups must not go to 5 V on an ESP32).                      */
const uint8_t RTC_ADDR = 0x68;
static uint8_t bcd2bin(uint8_t v) { return (uint8_t)((v >> 4) * 10 + (v & 0x0F)); }
static uint8_t bin2bcd(int v) { return (uint8_t)(((v / 10) << 4) | (v % 10)); }
static bool bcdOk(uint8_t v) { return (v & 0x0F) <= 9 && (v >> 4) <= 9; }

static bool rtcReg(uint8_t reg, uint8_t *out, uint8_t n) {
  Wire.beginTransmission(RTC_ADDR);
  Wire.write(reg);
  if (Wire.endTransmission() != 0) return false;
  if (Wire.requestFrom((int)RTC_ADDR, (int)n) != n) return false;
  for (uint8_t i = 0; i < n; i++) out[i] = (uint8_t)Wire.read();
  return true;
}

static bool rtcPut(uint8_t reg, uint8_t v) {
  Wire.beginTransmission(RTC_ADDR);
  Wire.write(reg);
  Wire.write(v);
  return Wire.endTransmission() == 0;
}

static int64_t daysFromCivil(int y, int m, int d) {   // days since 1970-01-01 (proleptic Gregorian)
  y -= m <= 2;
  const int era = (y >= 0 ? y : y - 399) / 400;
  const int yoe = y - era * 400;
  const int doy = (153 * (m + (m > 2 ? -3 : 9)) + 2) / 5 + d - 1;
  const int doe = yoe * 365 + yoe / 4 - yoe / 100 + doy;
  return (int64_t)era * 146097 + doe - 719468;
}

// false = no answer, the oscillator stopped at some point (new module, flat cell), or a time that makes no sense
bool rtcRead(time_t &out, const char *&why) {
  uint8_t st = 0, r[7] = {0};
  if (!rtcReg(0x0F, &st, 1) || !rtcReg(0x00, r, 7)) { why = "it did not answer on I2C"; return false; }
  if (st & 0x80) { why = "its time was never set, or its coin cell went flat"; return false; }
  const uint8_t sec = r[0] & 0x7F, mnt = r[1] & 0x7F, day = r[4] & 0x3F, mon = r[5] & 0x1F, yr = r[6];
  const uint8_t hr = (r[2] & 0x40) ? (r[2] & 0x1F) : (r[2] & 0x3F);
  if (!bcdOk(sec) || !bcdOk(mnt) || !bcdOk(hr) || !bcdOk(day) || !bcdOk(mon) || !bcdOk(yr)) { why = "its time makes no sense"; return false; }
  int hh = bcd2bin(hr);
  if (r[2] & 0x40) hh = hh % 12 + ((r[2] & 0x20) ? 12 : 0);   // 12-hour form (we always write 24-hour)
  const int ss = bcd2bin(sec), mi = bcd2bin(mnt), dd = bcd2bin(day), mo = bcd2bin(mon), yy = 2000 + bcd2bin(yr);
  if (ss > 59 || mi > 59 || hh > 23 || dd < 1 || dd > 31 || mo < 1 || mo > 12 || yy < 2024) { why = "its time makes no sense"; return false; }
  out = (time_t)(daysFromCivil(yy, mo, dd) * 86400LL + hh * 3600L + mi * 60L + ss);
  return true;
}

// Sets the module to epoch e (UTC), clears the "oscillator stopped" flag, and reads it back to be sure.
bool rtcWrite(time_t e) {
  struct tm t;
  gmtime_r(&e, &t);
  if (t.tm_year + 1900 < 2024 || t.tm_year + 1900 > 2099) return false;
  Wire.beginTransmission(RTC_ADDR);
  Wire.write((uint8_t)0x00);
  Wire.write(bin2bcd(t.tm_sec > 59 ? 59 : t.tm_sec));
  Wire.write(bin2bcd(t.tm_min));
  Wire.write(bin2bcd(t.tm_hour));               // bit 6 clear = 24-hour form
  Wire.write((uint8_t)(t.tm_wday + 1));
  Wire.write(bin2bcd(t.tm_mday));
  Wire.write(bin2bcd(t.tm_mon + 1));
  Wire.write(bin2bcd((t.tm_year + 1900) % 100));
  if (Wire.endTransmission() != 0) return false;
  uint8_t ctl = 0, st = 0;
  if (!rtcReg(0x0E, &ctl, 1) || !rtcReg(0x0F, &st, 1)) return false;
  if ((ctl & 0x80) && !rtcPut(0x0E, ctl & 0x7F)) return false;   // keep the oscillator running on the coin cell
  if (!rtcPut(0x0F, st & 0x7F)) return false;                    // clear "oscillator stopped": the time is good from here
  time_t back = 0;
  const char *why = "";
  if (!rtcRead(back, why)) return false;
  const long diff = (long)(back - e);
  return diff >= -2 && diff <= 2;
}
#endif

void setClock(int32_t d, int hh, int mm) {
  struct tm t = {};
  t.tm_year = d / 10000 - 1900; t.tm_mon = d / 100 % 100 - 1; t.tm_mday = d % 100;
  t.tm_hour = hh; t.tm_min = mm; t.tm_isdst = -1;
  time_t e = mktime(&t);         // local time (BUOY_TZ)
  struct timeval tv; tv.tv_sec = e; tv.tv_usec = 0;
  settimeofday(&tv, NULL);
  prefs.putLong64("clock", (int64_t)e);
  clockRestored = false;
#if RTC_ON
  rtcTimeOk = rtcWrite(e);       // false: no module, or it did not take the time
  if (rtcTimeOk) rtcFound = true;
#endif
}

void restoreState();             // defined with the demo code below

/* Close the accumulated day: it becomes a row only if it has at least `minReadings` chl readings.
   minReadings is 48 by default (the training rule, MIN_READINGS); `minread <n>` changes it. The bench
   tanks use `minread 1`: one reading is the day's value (owner's decision, 2026-12-08). The features are
   built the same way either way, but a day made of 1 reading is noisier than the 48+ reading days the
   model was trained on. The DAY line and the L line both state the reading count. */
void closeDay() {
  if (acc.date == 0) return;
  if (typedSession) {            // a real sensor day must not be mixed into typed days
    Serial.println("note: a sensor day is closing: the typed-day session ends and the stored data is back");
    restoreState();
  }
  if (acc.date == takeDate) {    // only after `tank off` on a day that already has its `take`
    Serial.print("DAY "); printDate(acc.date);
    Serial.println(" already has its value from `take`: the automatic readings of that day are not used");
    return;
  }
  if (acc.nChl >= minReadings) {
    DayRec r;
    r.date = acc.date;
    r.chl = (float)(acc.sChl / acc.nChl);
    r.temp = acc.nTemp ? (float)(acc.sTemp / acc.nTemp) : NAN;
    r.sal = acc.nSal ? (float)(acc.sSal / acc.nSal) : NAN;
    r.dox = NAN;                 // no DO sensor: the model fills the training median
    r.clim = NAN;                // per-month table (`clim`), else NAN
    Serial.printf("DAY "); printDate(acc.date);
    Serial.printf(" closed: %u chl readings (needs %u; %u rejected), %u temp, %u sal, %u pH readings; pH mean %.2f\n",
                  acc.nChl, minReadings, acc.nBad, acc.nTemp, acc.nSal, acc.nPh, acc.nPh ? acc.sPh / acc.nPh : NAN);
    if (acc.nChl < MIN_READINGS)
      Serial.printf("note: this day has %u chl readings; the model was trained on days with %d or more\n", acc.nChl, MIN_READINGS);
    dayReadings = acc.nChl;      // printed on this day's L line
    addDay(r, N_PUSH);
    dayReadings = -1;
  } else {
    Serial.printf("DAY "); printDate(acc.date);
    Serial.printf(" dropped: %u chl readings < %u (%u rejected); no forecast, the treatment loop does not step\n",
                  acc.nChl, minReadings, acc.nBad);
    bulletin(N_PUSH, "Buoy check needed",
             siteName + " " + dateStr(acc.date) + ": only " + String(acc.nChl) + " of " + String(minReadings) +
             " chlorophyll readings yesterday, so no forecast was made. Check the fluorometer, power and fouling.");
  }
}

#if USE_WIFI
void webPush(const Sample &s) {
  webBuf[webHead] = {(uint32_t)time(NULL), s.temp, s.phV, s.ph, s.fl, s.chl};
  webHead = (webHead + 1) % WEB_KEEP;
  if (webN < WEB_KEEP) webN++;
}

String jnum(float v, int dp) { return isnan(v) ? String("null") : String(v, dp); }

static const char WEB_PAGE[] PROGMEM = R"HTML(<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>HAB buoy</title><style>
:root{--bg:#f3f5f6;--card:#fff;--ink:#16202a;--dim:#5d6b78;--line:#d9e0e5;--ok:#0f7b54;--warn:#b25a00;--bad:#b3261e;--acc:#0b6e8f}
@media (prefers-color-scheme:dark){:root{--bg:#10161b;--card:#18212a;--ink:#e6edf2;--dim:#93a3b1;--line:#2a3742;--ok:#4cc38a;--warn:#f0a44b;--bad:#ff7b72;--acc:#5ab8d8}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 system-ui,Segoe UI,Arial,sans-serif}
main{max-width:900px;margin:0 auto;padding:16px}h1{font-size:19px;margin:0 0 8px}
.p{display:inline-block;padding:2px 10px;border-radius:99px;font-size:13px;font-weight:600;border:1px solid var(--line);margin:0 6px 6px 0}
.g{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));margin-top:8px}
.c{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.k{font-size:12px;color:var(--dim);text-transform:uppercase;letter-spacing:.05em}
.v{font-size:28px;font-weight:650;font-variant-numeric:tabular-nums}.u{font-size:14px;color:var(--dim);font-weight:400}
.n{font-size:12.5px;color:var(--dim);min-height:18px}canvas{width:100%;height:44px;display:block;margin-top:6px}
button{margin-top:12px;padding:8px 16px;border:0;border-radius:7px;background:var(--acc);color:#fff;font:inherit;font-weight:600}
</style></head><body><main><h1 id="h">HAB buoy</h1>
<div><span class="p" id="a">forecast</span><span class="p" id="t">treatment</span><span class="p" id="r">relay</span><span class="p" id="r2">relay 2</span></div>
<div class="n" id="m"></div><div class="g" id="g"></div><button id="b">Read now</button>
</main><script>
const T=[["temp","Temperature","°C",2,1],["ph","pH","",2,3],["phv","pH pin voltage","V",3,2],["fl","Light signal","counts",1,4],["chl","Chlorophyll","µg/L",2,5]];
const N={ph:"needs the two buffers",chl:"needs blank + chlk calibration"};const g=document.getElementById("g");
for(const [k,n,u] of T)g.insertAdjacentHTML("beforeend",`<div class="c"><div class="k">${n}</div><div class="v"><span id="v${k}">–</span> <span class="u">${u}</span></div><div class="n" id="n${k}"></div><canvas id="c${k}" width="360" height="88"></canvas></div>`);
function sp(id,v){const c=document.getElementById(id),x=c.getContext("2d"),w=c.width,h=c.height;x.clearRect(0,0,w,h);const a=v.filter(q=>q!==null);if(a.length<2)return;
let lo=Math.min(...a),hi=Math.max(...a);if(hi-lo<1e-9){hi+=1;lo-=1}x.strokeStyle=getComputedStyle(document.documentElement).getPropertyValue("--acc");x.lineWidth=3;x.beginPath();let pen=0;
v.forEach((q,i)=>{if(q===null){pen=0;return}const px=i/(v.length-1)*(w-6)+3,py=h-6-(q-lo)/(hi-lo)*(h-12);pen?x.lineTo(px,py):x.moveTo(px,py);pen=1});x.stroke()}
function pill(id,t,k){const e=document.getElementById(id);e.textContent=t;e.style.color=`var(--${k})`;e.style.borderColor=`var(--${k})`}
async function tick(){let d;try{d=await (await fetch("/data")).json()}catch(e){document.getElementById("m").textContent="buoy not reachable";return}
document.getElementById("h").textContent="HAB buoy: "+d.site;
pill("a","forecast "+(d.alert?"ALERT":"idle")+(d.p===null?"":" (risk "+d.p.toFixed(2)+")"),d.alert?"bad":"ok");
pill("t","treatment "+(d.treat?"ON":"idle")+(d.outputs=="LIVE"?"":" · outputs "+d.outputs),d.outputs=="STOPPED"?"bad":d.treat?"warn":"ok");pill("r",(d.out=="one"?"relay ":"relay 1 air ")+(d.relay?"ON":"off"),d.relay?"warn":"ok");
pill("r2","relay 2 pump "+(d.relay2?"ON":"off")+" · out "+d.out,d.relay2?"warn":"ok");
const L=d.s.at(-1);document.getElementById("m").textContent=(d.demo?"DEMO replay of a real 2023 season · ":"")+(d.day?"day "+d.day+", chl "+(d.daychl===null?"–":d.daychl)+" µg/L · ":"")+"self-test "+d.selftest+" · stored days "+d.days+" · "+d.s.length+" readings"+(L?" · last "+Math.max(0,d.now-L[0])+" s ago":"");
for(const [k,,,dp,i] of T){const q=L?L[i]:null;document.getElementById("v"+k).textContent=q===null?"–":q.toFixed(dp);document.getElementById("n"+k).textContent=q===null?(N[k]||"no reading"):"";sp("c"+k,d.s.map(a=>a[i]))}}
document.getElementById("b").onclick=async()=>{await fetch("/read");tick()};tick();setInterval(tick,5000);
</script></body></html>)HTML";

void webData() {
  String site = siteName;
  site.replace("\\", ""); site.replace("\"", "");
  String j = "{\"site\":\"" + site + "\",\"now\":" + String((uint32_t)time(NULL)) + ",\"alert\":" + (alertOn ? "true" : "false") +
             ",\"p\":" + jnum(lastP, 4) + ",\"relay\":" + (relayOn ? "true" : "false") +
             ",\"relay2\":" + (relay2On ? "true" : "false") + ",\"out\":\"" + outName() + "\",\"outputs\":\"" + outputsName() + "\",\"treat\":" + (ls.on ? "true" : "false") +
             ",\"selftest\":\"" + (selftestFails == 0 ? "PASS" : selftestFails < 0 ? "not run" : "FAIL") + "\",\"days\":" + String(hist.n) +
             ",\"demo\":" + (demoOn ? "true" : "false") +
             ",\"day\":" + (hist.n ? String("\"") + dateStr(hist.r[hist.n - 1].date) + "\"" : String("null")) +
             ",\"daychl\":" + (hist.n ? jnum(hist.r[hist.n - 1].chl, 1) : String("null")) + ",\"s\":[";
  for (int i = 0; i < webN; i++) {
    const WebSample &w = webBuf[(webHead - webN + i + WEB_KEEP) % WEB_KEEP];
    if (i) j += ",";
    j += "[" + String(w.t) + "," + jnum(w.temp, 2) + "," + jnum(w.phV, 3) + "," + jnum(w.ph, 2) + "," + jnum(w.fl, 1) + "," + jnum(w.chl, 2) + "]";
  }
  j += "]}";
  web.sendHeader("Cache-Control", "no-store");
  web.send(200, "application/json", j);
}

void webStart() {
  web.on("/", []() { web.send_P(200, "text/html; charset=utf-8", WEB_PAGE); });
  web.on("/data", webData);
  web.on("/read", []() { webPush(takeSample()); web.send(200, "text/plain", "ok"); });   // shown, not stored in the day
  web.begin();
}

void printNet() {
  Serial.printf("web page: hotspot \"%s\" %s", AP_NAME, apOn ? "http://" : "off");
  if (apOn) Serial.print(WiFi.softAPIP());
  if (WiFi.status() == WL_CONNECTED) { Serial.print("   on your Wi-Fi http://"); Serial.print(WiFi.localIP()); }
  Serial.println();
}
#endif

void sampleTick() {
  Sample s = takeSample();
  printSample(s);
#if USE_WIFI
  webPush(s);
#endif
#if USE_LCD
  lcdShow();
#endif
  if (!clockOk()) { Serial.println("clock not set: send `date yyyy-mm-dd hh:mm` (or enable Wi-Fi); sample not stored"); return; }
  int32_t today = localDate();
  if (acc.date != today) { closeDay(); clearAcc(today); }
  const char *why = chlReject(s);      // failed, saturated or negative readings stay out of the day's mean
  if (why) {
    acc.nBad++;
    Serial.printf("REJECT chl reading (%s): left out of the day; %u rejected today\n", why, acc.nBad);
  } else if (!isnan(s.chl)) { acc.sChl += s.chl; acc.nChl++; }
  if (!isnan(s.temp)) { acc.sTemp += s.temp; acc.nTemp++; }
  if (!isnan(s.sal))  { acc.sSal += s.sal;   acc.nSal++; }
  if (!isnan(s.ph))   { acc.sPh += s.ph;     acc.nPh++; }
  saveAcc();
  prefs.putLong64("clock", (int64_t)time(NULL));   // a reboot resumes from here (minus the downtime)
}

/* `take` -- TANK MODE: read the tank the head is in NOW and make that today's value (2026-12-08).
   Why: on the bench one head is carried from tank to tank, so the buoy's own 15-minute readings would
   average in readings taken in air or in another tank, and a day that closes at midnight is scored a
   day late. In tank mode the board therefore reads only when told to.
   What it does, in order:
     1. refuses if anything makes the reading or its date doubtful (see each ERR below); a refusal
        stores nothing and switches nothing, so `take` can simply be sent again;
     2. takes TAKE_READS quick reads and averages them. ALL of them must be good: one failed,
        saturated or negative read usually means the head is out of the water or light is leaking in;
     3. stores the mean as today's row, exactly as a closed buoy day is stored (addDay): the forecast
        is scored and the treatment loop steps once, at once. `stop`, the loop's own safety stop and
        every rule in loop_control.h apply as on any sensor day. A `take` is a real reading, never dry.
   One `take` per calendar day. A second one is refused: the loop has already acted on the first (a
   dose may already be in the tank), so there is no redo. Write a wrong reading in the notebook.
   What the forecast gets: chlorophyll from this reading; temperature and salinity only if those
   sensors are built in (else missing); oxygen always missing; climatology from the `clim` table if
   one was loaded. Missing inputs are filled with the training medians inside bloom_prob(), the same
   as on a buoy day. Nothing is made up here. */
void takeReading() {
  if (!tankMode) { Serial.println("ERR `take` works only in tank mode (`tank on`). In buoy mode the board samples by itself; `read` shows one reading without storing it."); return; }
  if (demoOn) { Serial.println("ERR a demo is running; send `demo off` first. Nothing was read."); return; }
  if (!clockOk()) { Serial.println("ERR the clock is not set, so the reading has no date. Send `date yyyy-mm-dd hh:mm`, then `take`. Nothing was read."); return; }
  if (clockRestored) {
    Serial.println("ERR the clock was restored from the last saved time after a restart, so it is late and today's date may be wrong. "
                   "Send `date yyyy-mm-dd hh:mm`, then `take`. Nothing was read.");
    return;
  }
  if (typedSession) {            // typed practice days must not be mixed with a real reading
    Serial.println("note: a real reading is being taken: the typed-day session ends and the stored data is back");
    restoreState();
  }
  int32_t today = localDate();
  int32_t last = hist.n ? hist.r[hist.n - 1].date : 0;
  if (last == today || takeDate == today) {
    Serial.print("ERR today ("); printDate(today);
    if (last == today) Serial.printf(") already has its reading: chl=%.2f ug/L.", (double)hist.r[hist.n - 1].chl);
    else Serial.print(") already has its reading.");
    Serial.println(" One reading per day is the day's value, and the treatment loop has already acted on it, so there is no redo. "
                   "Nothing was read or changed. If that reading was wrong, write it in the notebook.");
    return;
  }
  if (last > today || (ls.histDay != LOOP_NO_DAY && loop_day_number(today) <= ls.histDay)) {
    Serial.print("ERR the board already holds a day dated "); printDate(last > today ? last : loop_date_of(ls.histDay));
    Serial.print(", which is not before today ("); printDate(today);
    Serial.println("): the clock is wrong. Send `date yyyy-mm-dd hh:mm`. Nothing was read.");
    return;
  }
  // ---- the quick reads
  double sChl = 0, sTemp = 0, sSal = 0, sPh = 0;
  int nChl = 0, nTemp = 0, nSal = 0, nPh = 0, nBad = 0, nNone = 0;
  float lo = NAN, hi = NAN;
  for (int i = 0; i < TAKE_READS; i++) {
    Sample s = takeSample();
    printSample(s);
#if USE_WIFI
    webPush(s);
#endif
    const char *why = chlReject(s);
    if (why) { nBad++; Serial.printf("REJECT quick read %d of %d (%s)\n", i + 1, TAKE_READS, why); }
    else if (isnan(s.chl)) nNone++;
    else {
      sChl += s.chl; nChl++;
      if (isnan(lo) || s.chl < lo) lo = s.chl;
      if (isnan(hi) || s.chl > hi) hi = s.chl;
    }
    if (!isnan(s.temp)) { sTemp += s.temp; nTemp++; }
    if (!isnan(s.sal))  { sSal += s.sal;   nSal++; }
    if (!isnan(s.ph))   { sPh += s.ph;     nPh++; }
  }
  if (nNone) {
    Serial.printf("ERR NOT stored: %d of %d quick reads gave no chlorophyll value. The calibration is missing (`cal` shows it; "
                  "set `blank` and `chlk`), or this build has no fluorometer. Nothing changed.\n", nNone, TAKE_READS);
    return;
  }
  if (nBad) {
    Serial.printf("ERR NOT stored: %d of %d quick reads were rejected (lines above). Check that the head is under water, "
                  "shaded and plugged in, then send `take` again. Nothing changed.\n", nBad, TAKE_READS);
    return;
  }
  DayRec r;
  r.date = today;
  r.chl = (float)(sChl / nChl);
  r.temp = nTemp ? (float)(sTemp / nTemp) : NAN;
  r.sal = nSal ? (float)(sSal / nSal) : NAN;
  r.dox = NAN;                   // no DO sensor: the model fills the training median
  r.clim = NAN;                  // per-month table (`clim`), else NAN
  Serial.print("TAKE "); printDate(today);
  Serial.printf(": chl=%.2f ug/L is today's value, the mean of %d quick reads (lowest %.2f, highest %.2f); temp=%.2f sal=%.3f pH=%.2f\n",
                (double)r.chl, nChl, (double)lo, (double)hi, (double)r.temp, (double)r.sal, nPh ? sPh / nPh : NAN);
  Serial.printf("note: this day is 1 reading (%d quick reads within seconds); the model was trained on days with %d or more readings\n",
                nChl, MIN_READINGS);
  takeDate = today;              // saved first: if the power fails from here on, today cannot be taken twice
  prefs.putInt("takeday", takeDate);
  dayReadings = 1;               // printed on this day's L line, with quick=<n>
  takeQuick = nChl;
  bool stored = addDay(r, N_PUSH);   // saves the row, scores it, steps the loop and switches the relays
  dayReadings = -1;
  takeQuick = 0;
  prefs.putLong64("clock", (int64_t)time(NULL));
  if (!stored) Serial.println("ERR the reading was NOT stored (see the line above)");
}

// ------------------------------------------------------------------ commands
void printClim() {
  Serial.print("clim");
  for (int m = 1; m <= 12; m++) Serial.printf(" %d=%.3g", m, (double)climTable[m]);
  Serial.println(isnan(climTable[1]) && isnan(climTable[7]) ? "   (missing months -> NAN -> training median)" : "");
}

void printCal() {
  Serial.printf("cal blank=%.1f chlk=%.5f gain=%c v686=%.3f v918=%.3f\n",
                cal.blank, cal.chlK, cal.gain, cal.v686, cal.v918);
}

// ------------------------------------------------------------------ LCD (16x2, PCF8574 backpack)
#if USE_LCD
/* Backpack wiring: P0 = RS, P1 = RW, P2 = EN, P3 = backlight, P4..P7 = D4..D7 (the common layout).
   Power it from 3.3 V unless a level shifter sits on SDA/SCL: at 5 V its pull-ups put 5 V on the
   ESP32's pins. At 3.3 V the text can be faint; turn the contrast screw. */
uint8_t lcdAddr = 0;

void lcdNibble(uint8_t nib, uint8_t rs) {
  uint8_t d = (uint8_t)(nib << 4) | 0x08 | rs;         // 0x08 = backlight on
  Wire.beginTransmission(lcdAddr); Wire.write(d | 0x04); Wire.endTransmission();   // EN high
  delayMicroseconds(2);
  Wire.beginTransmission(lcdAddr); Wire.write(d); Wire.endTransmission();          // EN low: latch
  delayMicroseconds(60);
}

void lcdByte(uint8_t v, uint8_t rs) { lcdNibble(v >> 4, rs); lcdNibble(v & 0x0F, rs); }

bool lcdBegin() {
  const uint8_t tryAddr[2] = {0x27, 0x3F};
  lcdAddr = 0;
  for (int i = 0; i < 2 && !lcdAddr; i++) {
    Wire.beginTransmission(tryAddr[i]);
    if (Wire.endTransmission() == 0) lcdAddr = tryAddr[i];
  }
  if (!lcdAddr) return false;
  delay(50);
  lcdNibble(3, 0); delay(5); lcdNibble(3, 0); delay(1); lcdNibble(3, 0); lcdNibble(2, 0);   // into 4-bit mode
  lcdByte(0x28, 0);    // 2 lines, 5x8 font
  lcdByte(0x0C, 0);    // display on, no cursor
  lcdByte(0x06, 0);    // move right after each character
  lcdByte(0x01, 0); delay(2);
  return true;
}

void lcdLine(uint8_t row, const char *text) {
  if (!lcdAddr) return;
  size_t n = strlen(text);
  lcdByte(0x80 | (row ? 0x40 : 0x00), 0);
  for (size_t i = 0; i < 16; i++) lcdByte(i < n ? text[i] : ' ', 1);
}

/* line 1: the forecast (or the demo day); line 2: water temperature and the treatment state */
void lcdShow() {
  if (!lcdAddr) return;
  char a[24], b[24];
  if (demoOn && hist.n) snprintf(a, sizeof(a), "DEMO %s", dateStr(hist.r[hist.n - 1].date).c_str());
  else if (isnan(lastP)) snprintf(a, sizeof(a), "No forecast yet");
  else snprintf(a, sizeof(a), "Risk %.2f %s", (double)lastP, alertOn ? "ALERT" : "ok");
  if (demoOn && !isnan(lastP)) snprintf(b, sizeof(b), "p%.2f %s T:%s", (double)lastP, alertOn ? "ALERT" : "ok", ls.on ? "ON" : "off");
  else if (isnan(tempC)) snprintf(b, sizeof(b), "--.-C Treat:%s", ls.on ? "ON" : "off");
  else snprintf(b, sizeof(b), "%.1fC Treat:%s", (double)tempC, ls.on ? "ON" : "off");
  lcdLine(0, a);
  lcdLine(1, b);
}
#endif

// ------------------------------------------------------------------ demo replay
/* put back what a demo displaced: the stored days and loop state (SENSOR mode), or an empty history */
void restoreState() {
  cutPulse("demo or typed days ended");
  typedSession = false;
  hist_clear(&hist); loop_reset(ls); alertOn = relayOn = relay2On = false; lastP = NAN; lastDate = 0;
#if SENSOR_MODE
  if (prefs.getBytesLength("hist") == sizeof(hist)) prefs.getBytes("hist", &hist, sizeof(hist));
  if (hist.n < 0 || hist.n > HIST_MAX) hist_clear(&hist);
  LoopState stored;
  if (prefs.getBytesLength("lstate") == sizeof(LoopState) && prefs.getBytes("lstate", &stored, sizeof(LoopState)) && stored.magic == LOOP_STATE_MAGIC) ls = stored;
#endif
  setOutputs();
  if (hist.n) scoreLatest(N_SILENT);
}

void demoStop(const char *why) {
  if (!demoOn) return;
  demoOn = false;
  restoreState();
  Serial.printf("DEMO %s: the real history and treatment state are back\n", why);
#if USE_LCD
  lcdShow();
#endif
}

void demoStart(int secPerDay, bool push) {
  demoOn = true; demoPush = push; demoIdx = 0;
  demoStepMs = (unsigned long)max(1, secPerDay) * 1000UL;
  demoLastMs = millis() - demoStepMs;
  cutPulse("demo started");
  typedSession = false;          // typed days in RAM are replaced by the demo
  hist_clear(&hist); loop_reset(ls); alertOn = relayOn = relay2On = false; lastP = NAN; lastDate = 0;
  setOutputs();
  Serial.printf("DEMO start: station %s, %d real days (after %d warm-up rows), %lu s per day, phone alerts %s. `demo off` stops it.\n",
                DEMO_STATION, DEMO_N - DEMO_WARMUP, DEMO_WARMUP, demoStepMs / 1000UL, push ? "on" : "off");
  Serial.println(dryTyped ? "DEMO is DRY: the relays stay off (`dry off` lets a demo or typed days switch them)"
                          : "DEMO is LIVE (`dry off` was sent): THE RELAYS WILL SWITCH. `dry on` stops that");
}

/* one stored day per step, through addDay like any other day; the warm-up rows go through at once, silently */
void demoTick() {
  if (!demoOn) return;
  bool warm = demoIdx < DEMO_WARMUP;
  if (!warm && millis() - demoLastMs < demoStepMs) return;
  demoLastMs = millis();
  if (demoIdx == DEMO_WARMUP) alertOn = false;        // so the first shown day can announce a warning
  DayRec r;
  memcpy_P(&r, &DEMO_ROWS[demoIdx], sizeof(r));
  addDay(r, warm ? N_SILENT : demoPush ? N_PUSH : N_SERIAL);
  if (++demoIdx >= DEMO_N) demoStop("finished");
}

void printLoop() {
  Serial.printf("loop mode=%c X=%ld T_on=%.2f T_off=%.2f C_ok=%.2f MAX_ON=%ld warm=%.2f floor=%.2f", lc.mode, (long)lc.X,
                (double)lc.tOn, (double)(0.8f * lc.tOn), (double)lc.cOk, (long)(lc.maxOnDays > 0 ? lc.maxOnDays : 4 * lc.X),
                (double)lc.warmMean, (double)lc.floorFrac);
  if (lc.pulseSec > 0) Serial.printf(" pulse=%us%s", lc.pulseSec, ls.skipNext ? "(skip next)" : "");
  Serial.printf(" out=%s", outName());
  if ((outMode == 'P' || outMode == 'B') && lc.pulseSec == 0) Serial.print(" (pulse is 0: the pump will not run; send `pulse <s>`)");
  Serial.printf(" treatment=%s episodes=%ld", ls.on ? "ON" : "idle", (long)ls.episodes);
  if (ls.on) { Serial.print(" next_check="); printDate(loop_date_of(ls.checkDay)); }
  Serial.printf(" outputs=%s\n", outputsName());
  // ---- warnings (2026-12-08): settings that quietly switch a safeguard off
  if (stopLatched) Serial.println("  STOPPED: manual safety stop is latched. Both relays stay OFF and no episode starts until `arm`.");
  else if (ls.safetyStop) Serial.println("  STOPPING: the stopped episode ends at the next scored day; the relays are already OFF.");
  if (dryNow()) Serial.println("  DRY: the data in memory is a demo or typed days, so the relays stay off (`dry off` to let them switch).");
  if (isnan(lc.warmMean)) {
    Serial.print("  WARNING: no warm-up mean (`warm <mean chl>`): the floor stop is OFF");
    Serial.println(lc.mode == 'R' ? ", and mode R can never start." : lc.mode == 'H' ? ", and the backup rule (handover) is OFF." : ".");
  } else if (!(lc.floorFrac > 0)) Serial.println("  WARNING: floor is 0: the floor stop is OFF.");
  if (lc.mode == 'F') Serial.println("  note: mode F has no backup rule; the backup rule is mode H (needs `warm`).");
  long maxOn = lc.maxOnDays > 0 ? lc.maxOnDays : 4 * lc.X;
  if (lc.X > 0 && maxOn % lc.X != 0)   // loop_control.h tests MAX_ON only on check days
    Serial.printf("  note: MAX_ON=%ld is tested only on check days (every X=%ld days), so an episode can run %ld days.\n",
                  maxOn, (long)lc.X, (maxOn / lc.X + 1) * lc.X);
}

void printPolarity() {
  Serial.printf("RELAYS: polarity=%s, so a relay is ON when its pin is %s and OFF when it is %s (GPIO %d and %d). Change: `polarity low|high`. Check: `relaytest`.\n",
                relayActiveLow ? "low" : "high", relayActiveLow ? "LOW" : "HIGH", relayActiveLow ? "HIGH" : "LOW", PIN_RELAY, PIN_RELAY2);
}

/* tank mode in one line: on or off, and whether today already has its reading */
void printTank() {
  if (!tankMode) { Serial.println("tank mode=off: the board samples by itself every 15 minutes and closes each day at midnight (buoy)"); return; }
  Serial.printf("tank mode=ON: no automatic readings, no midnight close; `take` stores 1 reading (%d quick reads) as the day's value. Today: ", TAKE_READS);
  if (!clockOk() || clockRestored) { Serial.println("clock not trustworthy, send `date yyyy-mm-dd hh:mm` before `take`"); return; }
  int32_t today = localDate();
  printDate(today);
  bool have = (hist.n && !typedSession && hist.r[hist.n - 1].date == today) || takeDate == today;
  Serial.println(have ? ", reading stored" : ", reading NOT taken yet");
}

void printStatus() {
  Serial.printf("site=\"%s\" mode=%s selftest=%s history=%ld days", siteName.c_str(), SENSOR_MODE ? "SENSOR" : "DEMO",
                selftestFails < 0 ? "not run" : selftestFails == 0 ? "PASS" : "FAIL", (long)hist.n);
  if (hist.n) { Serial.print(" ("); printDate(hist.r[0].date); Serial.print(".."); printDate(hist.r[hist.n - 1].date); Serial.print(")"); }
  Serial.printf(" last_p=%.4f state=%s relay=%s relay2=%s out=%s threshold=%.2f\n", (double)lastP, alertOn ? "ALERT" : "idle",
                relayOn ? "ON" : "off", relay2On ? "ON" : "off", outName(), (double)BLOOM_THRESHOLD);
  printLoop();
  printPolarity();
  printClim();
  Serial.printf("minread=%u (chl readings a day needs; the model was trained with %d)%s\n", minReadings, MIN_READINGS,
                minReadings < MIN_READINGS ? "  NOTE: fewer than training; say so in the write-up" : "");
#if SENSOR_MODE
  printCal();
  printGain();
  Serial.printf("sensors: ds18b20=%d tsl2591=%d ezo_ec=%d ph=%d  today=", USE_DS18B20, USE_TSL2591, USE_EZO_EC, USE_PH);
  if (acc.date) printDate(acc.date); else Serial.print("-");
  Serial.printf(" chl_readings=%u/%u rejected=%u  clock=%s\n", acc.nChl, minReadings, acc.nBad, clockOk() ? "set" : "NOT SET");
  if (clockRestored) Serial.println("  WARNING: the clock was restored from the last saved time after a restart, so it is late by "
                                    "however long the board was off. Send `date yyyy-mm-dd hh:mm`.");
#if RTC_ON
  Serial.printf("rtc: DS3231 clock module %s\n", !rtcFound ? "not found (the date must be typed after a power cut)"
                : rtcTimeOk ? "found; it keeps the date through a power cut" : "found but NOT SET: send `date yyyy-mm-dd hh:mm` once");
#endif
  printTank();
#endif
#if USE_WIFI
  Serial.printf("wifi ssid=\"%s\" pass=%s ntfy_topic=\"%s\" connected=%s\n", wifiSsid.c_str(),
                wifiPass.length() ? "****" : "(none)", ntfyTopic.c_str(), WiFi.status() == WL_CONNECTED ? "yes" : "no");
  printNet();
#endif
}

void printHelp() {
  Serial.println("demo:   day <yyyy-mm-dd> <chl> <temp> <sal> <do> [clim]   vec <23 numbers>");
  Serial.println("        status  reset [yes]  selftest  hist  site [<name>]  clim [<month> <value>]  climclear  help");
  Serial.println("        demo [<seconds per day>] [nopush]   demo off     (replays a real season; real data is kept)");
  Serial.println("        dry on|off   typed days and demo: relays stay off (on, the default at every boot) or switch (off)");
  Serial.println("loop:   x <1-30 days>  cok <ug/L>  ton <0.01-1>  mode F|R|H  warm <mean chl|nan>  floor <0-1>  maxon <0-365 days>");
  Serial.printf("        pulse <0-%u s>  skip  loop  out one|air|pulse|both   (relay 1 = GPIO 26 air, relay 2 = GPIO 27 pump)\n", PULSE_MAX_S);
  Serial.println("safety: stop   both relays OFF now, remembered over a reboot, nothing restarts until:   arm");
  Serial.println("        polarity low|high   pin level that means relay ON (saved)     relaytest   clicks each relay 1 s");
  Serial.println("        minread <1-96>   chl readings a day needs (default 48 = training; bench tanks 1)");
#if SENSOR_MODE
  Serial.println("sensor: read  date <yyyy-mm-dd> <hh:mm>  rtc  blank  chlk <k>  gain [auto|l|m|h|x]  cal686  cal918  cal  calclear");
  Serial.println("tank:   tank on|off   bench tanks: no automatic readings, no midnight close (saved; default off = buoy)");
  Serial.printf("        take   tank mode: read now (%d quick reads), store the mean as TODAY's value, step the loop. Once a day, no redo\n", TAKE_READS);
#endif
#if USE_WIFI
  Serial.println("wifi:   wifi <ssid>  wifipass <password>  ntfy <topic>  ntfytest  ap on|off  ip");
#endif
}

void printHist() {
  for (int i = 0; i < hist.n; i++) {
    const DayRec &d = hist.r[i];
    printDate(d.date);
    Serial.printf(" chl=%.4g temp=%.4g sal=%.4g do=%.4g clim=%.4g\n", d.chl, d.temp, d.sal, d.dox, d.clim);
  }
  if (!hist.n) Serial.println("history empty");
}

void printGain() {
#if USE_TSL2591
  if (!tslOk) { Serial.println("fluor: TSL2591 not found"); return; }
  float lim = tslLimit();
  Serial.printf("fluor gain=%c (%s, x%.0f) integration=%.0fms full_scale=%.0f step_down>=%.0f step_up<%.0f auto_build=%d\n",
                GAIN_CH[gainIdx], autoGain ? "auto" : "locked", (double)GAIN_X[gainIdx], (double)tslMs(), (double)lim,
                (double)(AG_DOWN * lim), (double)(AG_UP * lim), AUTO_GAIN);
#endif
}

/* `gain auto` (AUTO_GAIN builds) or `gain l|m|h|x` to lock one gain; `gain` alone shows it */
void setGain(const char *arg) {
#if USE_TSL2591
  if (!tslOk) { Serial.println("fluor: TSL2591 not found"); return; }
  if (arg && !strcmp(arg, "auto")) {
#if AUTO_GAIN
    autoGain = true; prefs.putBool("gauto", true);
#else
    Serial.println("gain auto: AUTO_GAIN is 0 in this build");
#endif
  } else if (arg) {
    char g = arg[0];
    if (g != 'l' && g != 'm' && g != 'h' && g != 'x') { Serial.println("ERR gain auto|l|m|h|x"); return; }
    autoGain = false; prefs.putBool("gauto", false);
    applyGain(gainIndex(g));
    if (cal.gain != g) {
      cal.gain = g; saveCal(); printCal();
      Serial.println("gain changed: fl stays in gain-x counts, so blank/chlk carry over if the gain ratio holds (README bench check)");
    }
  }
  printGain();
#else
  (void)arg; Serial.println("fluor: USE_TSL2591 is 0");
#endif
}

/* rest of the line after the command word (keeps spaces, e.g. an SSID) */
const char *restOf(const char *line, const char *cmd) {
  const char *p = line + strlen(cmd);
  while (*p == ' ' || *p == '\t') p++;
  return p;
}

void handleLine(char *line) {
  while (*line == ' ' || *line == '\t') line++;
  size_t L = strlen(line);
  while (L && (line[L - 1] == '\r' || line[L - 1] == ' ' || line[L - 1] == '\t')) line[--L] = '\0';
  if (!L) return;
  char raw[128];                 // copy for commands that need the raw rest of the line
  strncpy(raw, line, sizeof(raw) - 1); raw[sizeof(raw) - 1] = '\0';

  char *a = strtok(line, " \t");
  if (!a) return;
  if (!strcmp(a, "day")) {
    char *t[6];
    for (int i = 0; i < 6; i++) t[i] = strtok(NULL, " \t");
    int32_t d = parse_date(t[0]);
    float v[5];
    bool ok = d && t[1];
    for (int i = 0; ok && i < 5; i++) ok = dataVal(t[i + 1], v[i]);   // each value: a number, or nan
    if (!ok) { Serial.println("ERR usage: day <yyyy-mm-dd> <chl> <temp> <sal> <do> [clim]   (numbers or nan); nothing stored"); Serial.println("P ? p=nan SKIP"); return; }
    if (demoOn) { Serial.println("ERR a demo is running; send `demo off` first"); Serial.println("P ? p=nan SKIP"); return; }
#if SENSOR_MODE
    // A typed day must never be mixed into real sensor days or step a live episode.
    if (!typedSession && (hist.n > 0 || ls.on)) {
      Serial.println("ERR this board holds sensor days or a running episode; a typed day would be mixed into them. "
                     "Use `demo` (keeps the real data), or erase first with `reset yes`.");
      Serial.println("P ? p=nan SKIP");
      return;
    }
#endif
    if (!typedSession) {
      typedSession = true;
      Serial.printf("note: typed days are kept in memory only, and they are %s\n",
                    dryTyped ? "DRY: the relays stay off (`dry off` lets them switch)" : "LIVE: THE RELAYS WILL SWITCH (`dry on` stops that)");
    }
    DayRec r = {d, v[0], v[1], v[2], v[3], v[4]};
    addDay(r, N_SERIAL);         // demo days print bulletins but never send ntfy
    return;
  }
  if (!strcmp(a, "vec")) {
    float x[BLOOM_NF];
    int n = 0;
    bool ok = true;
    for (char *t; ok && n < BLOOM_NF && (t = strtok(NULL, " \t,")); n++) ok = dataVal(t, x[n]);
    if (!ok) { Serial.printf("ERR vec: value %d is not a number or nan\n", n); return; }
    if (n != BLOOM_NF) { Serial.printf("ERR vec needs %d numbers, got %d\n", BLOOM_NF, n); return; }
    printFeatures("vec", x);
    float p = bloom_prob(x);
    applyForecast(0, p, NAN, false, N_SILENT);
    Serial.printf("P vec p=%.6f %s\n", (double)p, p >= BLOOM_THRESHOLD ? "ALERT" : "idle");
    return;
  }
  char *b = strtok(NULL, " \t");
  char *c = strtok(NULL, " \t");
  if (!strcmp(a, "status")) { printStatus(); return; }
  if (!strcmp(a, "help")) { printHelp(); return; }
  if (!strcmp(a, "hist")) { printHist(); return; }
  if (!strcmp(a, "site")) {
    const char *n = restOf(raw, "site");
    if (*n) { siteName = n; prefs.putString("site", siteName); }
    Serial.printf("site=\"%s\"\n", siteName.c_str());
    return;
  }
  if (!strcmp(a, "selftest")) { selftestFails = run_selftest(); return; }
  if (!strcmp(a, "demo")) {
    if (b && !strcmp(b, "off")) { if (demoOn) demoStop("stopped"); else Serial.println("no demo is running"); return; }
    long sec = 2;
    bool push = true;
    char *opt[2] = {b, c};
    for (int i = 0; i < 2; i++) {
      if (!opt[i]) continue;
      if (!strcmp(opt[i], "nopush")) push = false;
      else if (!intArg(opt[i], 1, 3600, sec)) { Serial.println("ERR demo [<seconds per day, 1-3600>] [nopush]   or   demo off"); return; }
    }
    if (ls.on && !sandbox()) {   // a demo borrows the relays' state: it would switch a real episode's air off
      Serial.println("ERR treatment is ON: a demo would switch its outputs off while it plays. Not started.");
      return;
    }
    demoStart((int)sec, push);
    return;
  }
  /* reset: erases the daily history, today's partial sums and the treatment-loop state. With real data
     on the board (stored sensor days, or an episode running) it needs the word `yes`, so a replay tool
     or a slip of the hand cannot wipe a live run. The manual stop (`stop`) is NOT cleared: only `arm` does that. */
  if (!strcmp(a, "reset")) {
    if (demoOn) { Serial.println("ERR a demo is running; send `demo off` first (the real data is then back)"); return; }
    bool live = ls.on && !sandbox();
#if SENSOR_MODE
    live = live || (!sandbox() && hist.n > 0);
#endif
    if (live && !(b && !strcmp(b, "yes"))) {
      Serial.printf("ERR reset would ERASE %ld stored days%s. Nothing was erased. To do it, send:  reset yes\n",
                    (long)hist.n, ls.on ? " and the RUNNING treatment episode" : "");
      return;
    }
    cutPulse("reset");
    typedSession = false;
    hist_clear(&hist); clearAcc(0); alertOn = relayOn = relay2On = false; lastP = NAN; lastDate = 0;
    loop_reset(ls); setOutputs();
    prefs.remove("hist"); prefs.remove("acc"); prefs.remove("lstate");
    takeDate = 0; prefs.remove("takeday");   // the history is gone, so today has no reading any more
    Serial.println("history and treatment loop cleared (calibration, climatology and loop settings kept)");
    if (stopLatched) Serial.println("the manual stop is still latched: send `arm` to allow treatment again");
    return;
  }
  if (!strcmp(a, "clim")) {
    if (b && c) {
      long m;
      float v;
      if (!intArg(b, 1, 12, m) || !dataVal(c, v) || v < 0) { Serial.println("ERR clim <month 1-12> <value >= 0 | nan>; nothing changed"); return; }
      climTable[m] = v;
      saveClim();
    }
    printClim();
    return;
  }
  // ---- manual safety stop. Acts at once, is remembered over a reboot, and holds until `arm`.
  if (!strcmp(a, "stop")) {
    cutPulse("stop");                                   // a running pump pulse ends here and is logged
    stopLatched = true;
    prefs.putBool("stopped", true);
    if (ls.on) ls.safetyStop = true;                    // the loop's own safety stop: the episode's OFF is logged at the next scored day
    setOutputs();                                       // both relays OFF now
    saveLoopState();
    Serial.println("STOP: both relays are OFF now. This is remembered over a reboot, and no treatment starts until `arm`.");
    printLoop();
    return;
  }
  if (!strcmp(a, "arm")) {
    if (!stopLatched) { Serial.println("not stopped; nothing to re-arm"); printLoop(); return; }
    stopLatched = false;
    prefs.putBool("stopped", false);
    setOutputs();
    Serial.println("ARMED: the manual stop is cleared; treatment can start again when the rules say so.");
    printLoop();
    return;
  }
  // ---- typed days and demo: relays off (dry, the default at every boot) or switching (`dry off`)
  if (!strcmp(a, "dry")) {
    if (b && strcmp(b, "on") && strcmp(b, "off")) { Serial.println("ERR dry on|off"); return; }
    if (b) {
      cutPulse("dry changed");
      dryTyped = !strcmp(b, "on");
      setOutputs();
    }
    Serial.println(dryTyped ? "dry on: typed days and `demo` leave the relays off (sensor days always switch them)"
                            : "dry OFF: typed days and `demo` WILL SWITCH THE RELAYS until `dry on` or a restart");
    return;
  }
  // ---- relay polarity (saved) and the bench click test
  if (!strcmp(a, "polarity")) {
    if (b && strcmp(b, "low") && strcmp(b, "high")) { Serial.println("ERR polarity low|high"); return; }
    if (b) {
      relayActiveLow = !strcmp(b, "low");
      prefs.putBool("rlow", relayActiveLow);
      setOutputs();              // the same ON/OFF decision, written with the new pin levels
    }
    printPolarity();
    return;
  }
  if (!strcmp(a, "relaytest")) {
    if (stopLatched) { Serial.println("ERR stopped: the relays stay off. Send `arm` first if you mean to test them."); return; }
    if (ls.on || demoOn) { Serial.println("ERR treatment is ON or a demo is running: no relay test now"); return; }
    printPolarity();
    Serial.println("RELAYTEST: relay 1 (GPIO 26, air) ON for 1 s ...");
    digitalWrite(PIN_RELAY, relayLevel(true)); delay(1000); digitalWrite(PIN_RELAY, relayLevel(false));
    delay(1000);
    Serial.println("RELAYTEST: relay 2 (GPIO 27, pump) ON for 1 s ...");
    digitalWrite(PIN_RELAY2, relayLevel(true)); delay(1000); digitalWrite(PIN_RELAY2, relayLevel(false));
    setOutputs();
    Serial.println("RELAYTEST done: both OFF. Right: each relay clicked on, its light was lit for 1 s, then it clicked off. "
                   "Wrong (lit all the time and dark for that 1 s): the polarity is the other one.");
    return;
  }
  if (!strcmp(a, "minread")) {
    long n;
    if (b && !intArg(b, 1, 96, n)) { Serial.println("ERR minread <1-96>   (96 = every 15-minute reading of a day); nothing changed"); return; }
    if (b) { minReadings = (uint16_t)n; prefs.putUShort("minread", minReadings); }
    Serial.printf("minread=%u: a day is stored and scored when it has at least %u chlorophyll reading%s.", minReadings, minReadings, minReadings == 1 ? "" : "s");
    Serial.println(minReadings < MIN_READINGS ? " NOTE: the model was trained on days with 48 or more; say so in the write-up." : "");
    return;
  }
  // ---- which relay channel does what (`out` alone shows it). Any timed pump run in progress is ended.
  if (!strcmp(a, "out")) {
    if (b) {
      char m = !strcmp(b, "one") ? 'O' : !strcmp(b, "air") ? 'A' : !strcmp(b, "pulse") ? 'P' : !strcmp(b, "both") ? 'B' : '\0';
      if (!m) { Serial.println("ERR out one|air|pulse|both"); return; }
      cutPulse("out changed");
      outMode = m; prefs.putUChar("omode", (uint8_t)m);
      setOutputs();
    }
    printLoop();
    return;
  }
  /* ---- treatment loop settings (same commands as the Uno alerter). Each value must be a number in
     the range shown, or the command is refused and nothing changes. These are only limits on what can
     be typed: the rules themselves (loop_control.h) and the defaults are unchanged. */
  bool loopCmd = true;
  const char *usage = NULL;      // set when the argument is refused
  float v;
  long n;
  if (!strcmp(a, "x") && b) { if (intArg(b, 1, 30, n)) lc.X = n; else usage = "x <days, 1-30>"; }
  else if (!strcmp(a, "cok") && b) { if (numArg(b, 0.01f, 1000.0f, v)) lc.cOk = v; else usage = "cok <ug/L, 0.01-1000>"; }
  else if (!strcmp(a, "ton") && b) { if (numArg(b, 0.01f, 1.0f, v)) lc.tOn = v; else usage = "ton <probability, 0.01-1>"; }
  else if (!strcmp(a, "mode") && b) {
    char m = toupper(b[0]);
    if (b[1] == '\0' && (m == 'F' || m == 'R' || m == 'H')) lc.mode = m; else usage = "mode F|R|H";
  }
  else if (!strcmp(a, "warm") && b) {      // `warm nan` clears it (the floor stop and backup rule then switch off)
    if (dataVal(b, v) && (isnan(v) || (v > 0 && v <= 10000.0f))) lc.warmMean = v; else usage = "warm <mean chl ug/L, above 0> | nan";
  }
  else if (!strcmp(a, "floor") && b) { if (numArg(b, 0.0f, 1.0f, v)) lc.floorFrac = v; else usage = "floor <fraction, 0-1; 0 = off>"; }
  else if (!strcmp(a, "maxon") && b) { if (intArg(b, 0, 365, n)) lc.maxOnDays = n; else usage = "maxon <days, 0-365; 0 = 4 x X>"; }
  else if (!strcmp(a, "pulse") && b) {
    if (intArg(b, 0, PULSE_MAX_S, n)) { cutPulse("pulse changed"); lc.pulseSec = (uint16_t)n; setOutputs(); }
    else usage = "pulse <seconds, 0-300; 0 = relay held>";
  }
  else if (!strcmp(a, "skip")) { ls.skipNext = true; saveLoopState(); }   // e.g. H2O2 residual > 0.5 mg/L at the check; kept over a reboot
  else if (strcmp(a, "loop")) loopCmd = false;
  if (usage) { Serial.printf("ERR `%s` refused, nothing changed. Usage: %s\n", raw, usage); return; }
  if (loopCmd) { saveLoopCfg(); printLoop(); return; }
  if (!strcmp(a, "climclear")) { for (int m = 0; m < 13; m++) climTable[m] = NAN; saveClim(); printClim(); return; }
#if SENSOR_MODE
  if (!strcmp(a, "read")) { printSample(takeSample()); return; }   // look only: never stored, in either mode
  // ---- tank mode: a head carried between bench tanks (2026-12-08). Saved; default off = buoy, unchanged
  if (!strcmp(a, "tank")) {
    if (b && strcmp(b, "on") && strcmp(b, "off")) { Serial.println("ERR tank on|off"); return; }
    bool want = b ? !strcmp(b, "on") : tankMode;
    if (want != tankMode) {
      if (demoOn) { Serial.println("ERR a demo is running; send `demo off` first"); return; }
      tankMode = want;
      prefs.putBool("tank", tankMode);
      // partial sums of automatic readings never cross the switch, in either direction
      if (acc.nChl || acc.nBad) Serial.printf("note: today's %u automatic chlorophyll reading(s) are dropped\n", (unsigned)(acc.nChl + acc.nBad));
      clearAcc(0);
      prefs.remove("acc");
    }
    printTank();
    return;
  }
  if (!strcmp(a, "take")) {
    if (b) { Serial.println("ERR `take` has no options. There is no redo: one reading per day. Nothing was read."); return; }
    takeReading();
    return;
  }
  if (!strcmp(a, "date")) {
    int32_t d = parse_date(b);
    int hh = 12, mm = 0;
    bool timeOk = !c || (sscanf(c, "%d:%d", &hh, &mm) == 2 && hh >= 0 && hh <= 23 && mm >= 0 && mm <= 59);
    if (!d || !timeOk) { Serial.println("ERR date <yyyy-mm-dd> <hh:mm>; the clock was not changed"); return; }
    setClock(d, hh, mm);
    Serial.print("clock set to "); printDate(localDate()); Serial.printf(" %02d:%02d\n", hh, mm);
#if RTC_ON
    Serial.println(rtcTimeOk ? "  saved to the DS3231 clock module: the date now survives a power cut"
                   : rtcFound ? "  WARNING: the DS3231 clock module did not take the time (check its wires and coin cell). "
                                "The date must be typed again after a power cut."
                   : "  no DS3231 clock module answered, so the date must be typed again after a power cut");
#endif
    return;
  }
  if (!strcmp(a, "rtc")) {
#if RTC_ON
    time_t rt = 0;
    const char *why = "";
    if (rtcRead(rt, why)) {
      struct tm t;
      localtime_r(&rt, &t);
      Serial.printf("rtc: the DS3231 says %04d-%02d-%02d %02d:%02d:%02d (local); the board's clock differs by %ld s\n",
                    t.tm_year + 1900, t.tm_mon + 1, t.tm_mday, t.tm_hour, t.tm_min, t.tm_sec, (long)(time(NULL) - rt));
    } else Serial.printf("rtc: no usable time from the DS3231: %s. Send `date yyyy-mm-dd hh:mm` to set it.\n", why);
#else
    Serial.println("rtc: USE_DS3231 is 0");
#endif
    return;
  }
  if (!strcmp(a, "blank")) {
    float f = readFluor().fl;
    if (isnan(f)) { Serial.println("blank NOT saved: no valid fluorometer reading (saturated or no sensor)"); printCal(); return; }
    cal.blank = f; saveCal(); printCal(); return;
  }
  if (!strcmp(a, "chlk") && b) {
    float k;
    if (!numArg(b, 1e-9f, 1e6f, k)) { Serial.println("ERR chlk <ug/L per count, above 0>; nothing changed"); return; }
    cal.chlK = k; saveCal(); printCal(); return;
  }
  if (!strcmp(a, "gain")) { if (b) for (char *q = b; *q; q++) *q = tolower(*q); setGain(b); return; }
  if (!strcmp(a, "cal686")) { cal.v686 = readPhVolts(); saveCal(); printCal(); return; }
  if (!strcmp(a, "cal918")) { cal.v918 = readPhVolts(); saveCal(); printCal(); return; }
  if (!strcmp(a, "cal")) { printCal(); return; }
  if (!strcmp(a, "calclear")) { cal = {CAL_MAGIC, NAN, NAN, NAN, NAN, 'm'}; saveCal(); printCal(); return; }
#endif
#if USE_WIFI
  if (!strcmp(a, "wifi")) { wifiSsid = restOf(raw, "wifi"); prefs.putString("ssid", wifiSsid); WiFi.disconnect(); Serial.printf("ssid=\"%s\"\n", wifiSsid.c_str()); return; }
  if (!strcmp(a, "wifipass")) { wifiPass = restOf(raw, "wifipass"); prefs.putString("pass", wifiPass); WiFi.disconnect(); Serial.println("password stored"); return; }
  if (!strcmp(a, "ntfy")) { ntfyTopic = b ? b : ""; prefs.putString("topic", ntfyTopic); Serial.printf("ntfy topic=\"%s\"\n", ntfyTopic.c_str()); return; }
  if (!strcmp(a, "ntfytest")) { ntfySend("HAB buoy test", String("Test message from the buoy. last p=") + String(lastP, 3)); return; }
  if (!strcmp(a, "ip")) { printNet(); return; }
  if (!strcmp(a, "ap") && b) {
    apOn = !strcmp(b, "on");
    prefs.putBool("ap", apOn);
    WiFi.mode(apOn ? WIFI_AP_STA : WIFI_STA);
    if (apOn) startHotspot();
    printNet();
    return;
  }
#else
  (void)raw; (void)restOf;
#endif
  Serial.println("? unknown command (send `help`)");
}

// ------------------------------------------------------------------ setup / loop
void blinkLed(int n, int ms) {
  for (int i = 0; i < n; i++) { digitalWrite(PIN_LED, HIGH); delay(ms); digitalWrite(PIN_LED, LOW); delay(ms); }
}

void setup() {
  /* Relays first. The polarity is a saved setting, so NVS is opened first (a few milliseconds, during
     which the relay pins are still inputs, as they are from reset); then both pins are driven to OFF
     before anything else runs. Nothing below switches a relay ON until a day is scored, and the
     self-test never touches the relay pins. */
  prefs.begin("buoy", false);
  relayActiveLow = prefs.getBool("rlow", RELAY_ACTIVE_LOW_DEFAULT);
  relayPinOff(PIN_RELAY);
  relayPinOff(PIN_RELAY2);
  stopLatched = prefs.getBool("stopped", false);   // a manual stop survives a reboot
  pinMode(PIN_LED, OUTPUT);
  pinMode(PIN_FLUOR_LED, OUTPUT);
  digitalWrite(PIN_FLUOR_LED, LOW);
  setOutputs();
  Serial.begin(115200);
  delay(500);
  Serial.println();
  Serial.println("buoy_esp32: Narragansett bloom forecast on the chip");
  printPolarity();
  Serial.println("RELAYS: both are OFF now. If a relay's light is ON at this point the polarity is wrong: "
                 "unplug the 12 V supply and send the other `polarity`.");
  if (stopLatched) Serial.println("STOPPED: a manual safety stop is latched from before the restart. Both relays stay OFF and no "
                                  "treatment starts until `arm`.");
  selftestFails = run_selftest();
  blinkLed(selftestFails ? 10 : 3, selftestFails ? 60 : 200);   // 3 slow = pass, 10 fast = FAIL

  setenv("TZ", BUOY_TZ, 1); tzset();
  minReadings = prefs.getUShort("minread", MIN_READINGS);
  if (minReadings < 1 || minReadings > 96) minReadings = MIN_READINGS;
  for (int m = 0; m < 13; m++) climTable[m] = NAN;
  if (prefs.getBytesLength("clim") == sizeof(climTable)) prefs.getBytes("clim", climTable, sizeof(climTable));
  Cal stored;
  if (prefs.getBytesLength("cal") == sizeof(Cal) && prefs.getBytes("cal", &stored, sizeof(Cal)) && stored.magic == CAL_MAGIC) cal = stored;
  siteName = prefs.getString("site", "buoy");
  loop_defaults(lc, BLOOM_THRESHOLD);
  loop_reset(ls);
  LoopCfg storedCfg;
  if (prefs.getBytesLength("lcfg") == sizeof(LoopCfg) && prefs.getBytes("lcfg", &storedCfg, sizeof(LoopCfg)) && storedCfg.magic == LOOP_CFG_MAGIC) lc = storedCfg;
  outMode = (char)prefs.getUChar("omode", 'O');
  if (outMode != 'A' && outMode != 'P' && outMode != 'B') outMode = 'O';
  hist_clear(&hist);
  clearAcc(0);
#if USE_TSL2591 || USE_EZO_EC || USE_LCD || RTC_ON
  Wire.begin(PIN_SDA, PIN_SCL);    // before the clock is restored: the DS3231 is read first
#endif
#if SENSOR_MODE
  if (prefs.getBytesLength("hist") == sizeof(hist)) prefs.getBytes("hist", &hist, sizeof(hist));
  if (hist.n < 0 || hist.n > HIST_MAX) hist_clear(&hist);
  if (prefs.getBytesLength("acc") == sizeof(acc)) prefs.getBytes("acc", &acc, sizeof(acc));
  tankMode = prefs.getBool("tank", false);         // default off: the buoy behaviour
  takeDate = prefs.getInt("takeday", 0);
  if (tankMode) clearAcc(0);                       // tank mode keeps no partial sums
#if RTC_ON
  {
    time_t rt = 0;
    const char *why = "";
    Wire.beginTransmission(RTC_ADDR);
    rtcFound = Wire.endTransmission() == 0;
    if (rtcFound && rtcRead(rt, why)) {
      struct timeval tv; tv.tv_sec = rt; tv.tv_usec = 0; settimeofday(&tv, NULL);
      rtcTimeOk = true;
      struct tm t;
      localtime_r(&rt, &t);
      Serial.print("clock set from the DS3231 clock module: "); printDate(localDate()); Serial.printf(" %02d:%02d\n", t.tm_hour, t.tm_min);
    } else if (rtcFound) Serial.printf("ds3231: clock module found, but %s. Send `date yyyy-mm-dd hh:mm` once; after that it keeps the date through a power cut.\n", why);
    else Serial.println("ds3231: no clock module at 0x68 (VCC to 3V3, GND, SDA 21, SCL 22). The board works without it, "
                        "but the date must be typed after a power cut.");
  }
#endif
  int64_t saved = prefs.getLong64("clock", 0);
  if (saved > 1600000000 && !clockOk()) {
    struct timeval tv; tv.tv_sec = (time_t)saved; tv.tv_usec = 0; settimeofday(&tv, NULL);
    clockRestored = true;        // late by however long the board was off, until `date` or Wi-Fi sets it
    Serial.print("WARNING: clock restored from the last saved time ("); printDate(localDate());
    Serial.println("). It is late by however long the board was off: send `date yyyy-mm-dd hh:mm`, or days will be stamped late.");
  }
  LoopState storedLoop;
  if (prefs.getBytesLength("lstate") == sizeof(LoopState) && prefs.getBytes("lstate", &storedLoop, sizeof(LoopState)) && storedLoop.magic == LOOP_STATE_MAGIC) ls = storedLoop;
  if (hist.n) Serial.printf("restored %ld days from NVS\n", (long)hist.n);
#endif
#if USE_DS18B20
  ds.begin();
#endif
#if USE_LCD
  if (lcdBegin()) Serial.printf("lcd: found at 0x%02X\n", lcdAddr);
  else Serial.println("lcd: not found at 0x27 or 0x3F (check SDA 21 / SCL 22 and its power)");
#endif
#if USE_TSL2591
  tslOk = tsl.begin();
  if (tslOk) {
    tsl.setTiming(TSL2591_INTEGRATIONTIME_200MS);
    autoGain = AUTO_GAIN && prefs.getBool("gauto", true);
    applyGain(autoGain ? 3 : gainIndex(cal.gain));   // auto starts at max gain and steps down in light
  } else Serial.println("fluor: TSL2591 not found (check SDA 21 / SCL 22)");
#endif
#if USE_EZO_EC
  // Temperature compensation at 25 C = none: the EZO then reports conductivity at the water's own
  // temperature, which is what PSS-78 needs (we pass the DS18B20 temperature to it ourselves).
  if (ezoCmd("T,25", 300).length() == 0) Serial.println("ezo-ec: no reply at 0x64 (I2C mode? wiring?)");
#endif
#if USE_WIFI
  wifiSsid = prefs.getString("ssid", "");
  wifiPass = prefs.getString("pass", "");
  ntfyTopic = prefs.getString("topic", "");
  apOn = prefs.getBool("ap", true);
  WiFi.mode(apOn ? WIFI_AP_STA : WIFI_STA);
  if (apOn) startHotspot();
  if (wifiSsid.length()) wifiUp(10000);
  webStart();
  printNet();
#endif
  if (hist.n) scoreLatest(N_SILENT);  // restore the LED/relay from the last stored day
#if USE_LCD
  lcdShow();
#endif
  printLoop();                   // the loop settings, with any warning (stop latched, no warm value, ...)
  if (minReadings != MIN_READINGS) Serial.printf("minread=%u: days are stored with %u chl reading(s), not the %d of training\n", minReadings, minReadings, MIN_READINGS);
#if SENSOR_MODE
  if (tankMode) printTank();     // said at every boot, so nobody waits for automatic readings that will not come
#endif
  Serial.printf("READY mode=%s. Send `help`, or a day line, e.g.  day 2023-08-03 6.87 22.66 27.44 6.35\n",
                SENSOR_MODE ? "SENSOR" : "DEMO");
}

char buf[512];
size_t len = 0;
unsigned long lastSampleMs = 0;
bool firstSample = true;

void loop() {
#if USE_WIFI
  web.handleClient();
#endif
  while (Serial.available()) {
    char ch = Serial.read();
    if (ch == '\n' || ch == '\r') { buf[len] = '\0'; if (len) handleLine(buf); len = 0; }
    else if (len < sizeof(buf) - 1) buf[len++] = ch;
  }
  demoTick();
  if (pumpEnded) { pumpEnded = false; Serial.println("PUMP off"); }   // the pump timer already switched it off
  if (pumpOn && millis() - pumpStartMs >= lc.pulseSec * 1000UL + 250UL) {   // backup: the timer did not fire
    pumpTimer.detach();
    pumpOn = false;
    setOutputs();
    Serial.println("PUMP off (backup check: the pump timer did not fire)");
  }
#if SENSOR_MODE
  if (tankMode) {
    // Tank mode: no automatic readings, and so nothing that could close a day at midnight. Only the
    // clock is still saved every 15 minutes, so a restart resumes close to the right time.
    if (millis() - lastSampleMs >= SAMPLE_MS) {
      lastSampleMs = millis();
      if (clockOk()) prefs.putLong64("clock", (int64_t)time(NULL));
    }
  } else if (!demoOn && ((firstSample && millis() > 10000) || millis() - lastSampleMs >= SAMPLE_MS)) {   // sampling waits for a demo
    firstSample = false;
    lastSampleMs = millis();
    sampleTick();
  }
#endif
}
