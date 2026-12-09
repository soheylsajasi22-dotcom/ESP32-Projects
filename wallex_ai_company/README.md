# 🤖 Wallex AI Trading Company

سیستم معاملاتی چندایجنتی خودمختار برای صرافی والکس / Autonomous multi-agent trading system for Wallex.

## معماری و ایجنت‌ها

- **مدیرعامل (CEO Agent)**: هماهنگی و تصمیم‌گیری نهایی
- **Market Intelligence**: جمع‌آوری داده‌های بازار و قیمت‌ها
- **Technical Analysis**: تحلیل تکنیکال پیشرفته (RSI, SMA, EMA, Bollinger)
- **Fundamental & News Agents**: بررسی اخبار و بنیادی
- **Risk Management Agent (نگهبان مستقل)**: دارای وتوی مطلق، کنترل سقف زیان روزانه (۲٪)، ریسک هر معامله (۰.۵٪)، و ممنوعیت فیوچرز و برداشت
- **Execution Agent**: اجرای امن سفارشات در والکس
- **Performance Auditor & Self-Learning**: حسابرسی معاملات و یادگیری مداوم

## ماژول‌ها

| فایل | نقش |
|---|---|
| `agents.py` | تعریف و هماهنگی ایجنت‌ها |
| `risk_manager.py` | مدیریت ریسک و وتوی معاملات |
| `wallex_connector.py` | اتصال به API والکس |
| `backtest.py` | بک‌تست استراتژی‌ها |
| `analytics.py` | تحلیل عملکرد |
| `database.py` | ذخیره‌سازی داده و تاریخچه |
| `dashboard.py` + `templates/` | داشبورد وب |
| `config.py` | پیکربندی |
| `tests.py` | تست‌ها |

## امنیت مالی و قوانین غیرقابل‌تغییر

- برداشت دارایی: **ممنوع**
- انتقال دارایی: **ممنوع**
- فیوچرز و اهرم: **غیرفعال در نسخه اول**
- کلیدهای API و اطلاعات محرمانه در متغیرهای محیطی محافظت می‌شوند.
