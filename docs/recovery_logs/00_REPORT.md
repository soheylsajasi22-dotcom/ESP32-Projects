# لاگ‌های بازیابی — YD-ESP32-23 V1.3

📄 گزارش کامل و تفسیر: **[`docs/recovery/RECOVERY_2026-12-09.md`](../recovery/RECOVERY_2026-12-09.md)**

## نتیجه یک‌خطی
۲۰۲۶-۱۲-۰۹ — فلش Recovery روی `COM11` **انجام نشد**؛ چیپ روی UART هیچ پاسخی نداد (۰ بایت در تمام تست‌ها). هیچ نوشتنی روی فلش صورت نگرفت.

## فایل‌های لاگ

| فایل | مرحله | نتیجه |
|---|---|---|
| `01_chip_id.txt` | `esptool chip_id` با `default_reset` | ❌ `No serial data received` |
| `02_chip_id_noreset.txt` | `esptool chip_id` با `no_reset` | ❌ همان خطا |
| `03_chip_id_retry.txt` | تلاش دوم پس از BOOT+RST دستی | ❌ همان خطا |
| `04_reset_matrix.txt` | ماتریس ۴ حالته DTR/RTS + SYNC خام | ❌ ۰ بایت در هر ۴ حالت |

> لاگ‌های خام به‌صورت UTF-8 و بدون BOM ذخیره شده‌اند (خروجی اصلی PowerShell از نوع UTF-16 بود).
