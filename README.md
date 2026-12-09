<div align="center">

# ⚡ ESP32-Projects

**Embedded systems portfolio — ESP32‑S3 firmware, hardware, and companion apps**
**نمونه‌کار سیستم‌های نهفته — فریم‌ور ESP32‑S3، سخت‌افزار و اپلیکیشن‌های همراه**

[![PlatformIO](https://img.shields.io/badge/PlatformIO-ESP32--S3-orange?style=flat-square&logo=platformio)](https://platformio.org/)
[![C++](https://img.shields.io/badge/C%2B%2B-Arduino-00599C?style=flat-square&logo=cplusplus)](https://www.arduino.cc/)
[![Flutter](https://img.shields.io/badge/Flutter-Dart-02569B?style=flat-square&logo=flutter)](https://flutter.dev/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

</div>

---

## 🎯 What this repo is · این مخزن چیست

A production‑grade embedded project: an **ESP32‑S3 power‑window controller for a real car**, with a
Persian mobile‑first web panel that lives entirely inside the firmware, OTA updates, BLE control,
and position estimation **without any position sensor**.

یک پروژهٔ نهفتهٔ واقعی و به‌کاررفته: **کنترلر شیشه‌بالابر خودرو روی ESP32‑S3**، با پنل وب فارسی
کاملاً داخل فریم‌ور، به‌روزرسانی OTA، کنترل BLE و تخمین موقعیت شیشه **بدون هیچ سنسور موقعیت**.

---

## 🧩 Projects in this repository · پروژه‌های این مخزن

| Project | Stack | What it is |
|---|---|---|
| **[Pride Window Controller](docs/PROJECT_NOTES.md)** | ESP32‑S3 · C++ · PlatformIO | کنترلر شیشه‌بالابر خودرو — پنل وب فارسی، OTA، BLE، تخمین موقعیت |
| **[Flutter companion app](assistant/flutter)** | Dart · Flutter | اپلیکیشن همراه برای کنترل و پایش از طریق BLE |
| **[Assistant / BLE protocol](assistant/PROTOCOL.md)** | C++ · Dart | پروتکل JSON خط‌به‌خط روی BLE با احراز هویت و تکه‌تکه‌سازی |
| **[Wallex AI trading](wallex_ai_company)** | Python | سیستم معاملاتی چندایجنتی با مدیریت ریسک و بک‌تست |
| **[Telegram bots](bot)** | Python · MCP | ربات سفارش، پل ارتباطی و ایجنت‌های فروش |

---

## 🚗 Pride Window Controller — highlights

Built for a **Pride 1389**, running on an **ESP32‑S3 (YD‑ESP32‑23 V1.3)**.

**Firmware**
- چهار لایه معماری با ناورداهای صریح (I1–I6) — منطق حرکت، ایمنی، تخمین، رابط
- مدل تخمین موقعیت **زمان + عدم‌قطعیت σ** با کالیبراسیون میانهٔ سه نمونه
- ژست‌های لمسی: دابل‌تپ و تریپل‌تپ با صحنه‌های قابل انتخاب
- صف صحنه‌ها: `close` `open` `vent` `park` `safety` — **هرگز دو موتور هم‌زمان**
- قفل ولتاژ پایین (۹٫۵V)، حداکثر زمان رله، زمان مردهٔ ۱۵۰ms بین تغییر جهت
- واچ‌داگ سخت‌افزاری + قطع رله‌ها هنگام OTA
- تشخیص لبهٔ مسیر از افت ولتاژ (sag) و اصلاح سرعت بر اساس ولتاژ باتری

**Connectivity & UI**
- پنل وب کامل داخل `PROGMEM` — بدون LittleFS، فلش با یک فایل
- OTA با ElegantOTA (+ Basic Auth اختیاری) و mDNS روی `pride.local`
- پل BLE (NimBLE) با پروتکل JSON، توکن یک‌بارمصرف، انتقال base64 و قطعه‌بندی امن نسبت به MTU
- لاگ ساختاریافته (۱۲۰ رویداد در RAM، ۲۰ رویداد در NVS، خروجی CSV)

**Hardware**
- ورودی‌های لمسی TTP223، درایور رله با 2N2222، سنسور INA219 روی I²C
- جدول پارتیشن دوگانه `app0`/`app1` برای OTA
- 📄 نقشهٔ کامل پین‌ها و سیم‌کشی: [`docs/WIRING.md`](docs/WIRING.md)

---

## 📦 Firmware releases

| Version | Status | Notes |
|---|---|---|
| `v6.0` | source of truth (`src/`) | BLE bridge + LED channels |
| `v5.6` | ✅ stable, ready to flash | Full panel + CSV logging |

📄 [`releases/MANIFEST.md`](releases/MANIFEST.md) — همهٔ باینری‌ها با جدول پارتیشن یکسان و قابلیت بازگشت.

---

## 🚀 Quick start

```bash
# build & flash
pio run -t upload --upload-port COMx

# serial monitor
pio device monitor -b 115200
```

```powershell
# or flash a release directly
esptool.py --chip esp32s3 --port COMx --baud 460800 write_flash 0x0 releases/car-control-pro-v5.6.bin
```

---

## 📚 Documentation

| Doc | Contents |
|---|---|
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | معماری چهار لایه و ناورداها |
| [`docs/WIRING.md`](docs/WIRING.md) | نقشهٔ پین‌ها، رله‌ها، تغذیه |
| [`docs/API.md`](docs/API.md) | اندپوینت‌های HTTP و پروتکل BLE |
| [`docs/PROJECT_NOTES.md`](docs/PROJECT_NOTES.md) | تصمیم‌های طراحی و درس‌گرفته‌ها |
| [`docs/CHANGELOG.md`](docs/CHANGELOG.md) | تاریخچهٔ نسخه‌ها |
| [`docs/recovery/`](docs/recovery) | گزارش‌های بازیابی و فلش |

---

## 🛡️ Safety-first design

این پروژه روی خودروی واقعی کار می‌کند، پس ایمنی ورودیِ طراحی است نه افزودنی:

- **Fail-safe:** قطع رله در بوت، در OTA و هنگام از دست رفتن ارتباط
- **Interlock:** زمان مردهٔ اجباری بین جهت‌ها + سقف زمان حرکت
- **Brown-out guard:** قفل حرکت زیر ۹٫۵ ولت
- **Local-only:** بدون اتصال ابری؛ کنترل از پنل محلی یا BLE

---

<div align="center">

**Built with care for real hardware — ساخته‌شده برای سخت‌افزار واقعی**

</div>
