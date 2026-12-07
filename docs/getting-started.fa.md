<div dir="rtl">

# شروع از صفر تا اولین ویدیو

لازم نیست چیزی از ویدیو یا برنامه‌نویسی بلد باشید. شما با Claude Code حرف می‌زنید و Claude با این اسکیل کار را انجام می‌دهد.

## ۱. نصب Claude Code

یکی را انتخاب کنید:
- **اپ دسکتاپ** (ساده‌ترین): Claude را از <https://claude.com/download> نصب کنید، وارد شوید و تب **Code** را باز کنید.
- **ترمینال:** راهنمای <https://docs.claude.com/en/docs/claude-code/setup>.

## ۲. گرفتن اسکیل

این ریپو خصوصی است؛ باید به اورگانیزیشن `nyxon-tech` در گیت‌هاب دسترسی داشته باشید.

</div>

```bash
gh auth login
gh repo clone nyxon-tech/nyxon-video-skill ~/nyxon-video-skill
```

<div dir="rtl">

## ۳. نصب همهٔ پیش‌نیازها (یک دستور)

**مک** (به [Homebrew](https://brew.sh) نیاز دارد):

</div>

```bash
bash ~/nyxon-video-skill/scripts/install-macos.sh
```

<div dir="rtl">

**اوبونتو / دبیان:**

</div>

```bash
bash ~/nyxon-video-skill/scripts/install-linux.sh
```

<div dir="rtl">

**ویندوز** (PowerShell؛ اسکریپت‌های `.sh` را بعداً در Git Bash اجرا کنید):

</div>

```powershell
powershell -ExecutionPolicy Bypass -File $HOME\nyxon-video-skill\scripts\install-windows.ps1
```

<div dir="rtl">

نصب‌کننده این‌ها را نصب می‌کند: Node.js 22 به بالا، FFmpeg، پایتون ۳، uv، گیت، GitHub CLI، یک کروم بدون رابط
برای رندر، اسکیل‌های HyperFrames، فونت وزیرمتن، و این اسکیل را در `~/.claude/skills/nyxon-video` وصل می‌کند.
در آخر «دکتر» اجرا می‌شود:

</div>

```bash
bash ~/nyxon-video-skill/scripts/doctor.sh
```

<div dir="rtl">

همه باید `ok` باشند. هر چیزی که `missing` باشد، دستور رفعش کنارش نوشته شده.

> اینترنت کند یا فیلتر است؟ [عیب‌یابی](../references/troubleshooting.md) را ببینید — رندر می‌تواند از کروم نصب‌شده
> روی سیستم استفاده کند و GSAP و فونت‌ها از قبل داخل اسکیل هستند.

## ۴. اولین ویدیو

Claude Code را در یک پوشه (مثلاً `~/videos`) باز کنید و بنویسید:

</div>

```
با اسکیل nyxon-video یک استوری ۱۵ ثانیه‌ای اینستاگرام برای کافهٔ «دانه» بساز:
آفر امروز ۲۰٪ تخفیف همهٔ لاته‌ها، آدرس: خیابان پارک، پلاک ۱۲. رنگ‌ها سبز تیره و کرم.
```

<div dir="rtl">

Claude یک کیت برند می‌سازد، پروژه را شروع می‌کند، صحنه‌ها را می‌نویسد، موزیک می‌سازد، چک و رندر می‌کند و فایل
`renders/….mp4` و یک برگهٔ پیش‌نمایش نشانتان می‌دهد. بعد فقط بگویید چه عوض شود: «عنوان بزرگ‌تر»، «آخرش آرام‌تر»، «نسخهٔ مربعی هم بده».

### از فیلم‌های خودتان

</div>

```
با اسکیل nyxon-video از فیلم‌ها و عکس‌های پوشهٔ ~/Desktop/opening یک ریلز ۲۰ ثانیه‌ای روی ضرب بساز،
با متن قلاب اول ویدیو و لوگوی ما در آخر.
```

<div dir="rtl">

### از ویدیوی صحبتی (یوتیوب / تیک‌تاک)

</div>

```
با اسکیل nyxon-video ویدیوی ~/Desktop/episode.mp4 را برای یوتیوب ادیت کن: مکث‌ها و «اِم»ها حذف شود،
زیرنویس فارسی، اسم من پایین تصویر، عنوان فصل‌ها، و کارت پایانی سابسکرایب.
```

<div dir="rtl">

پرامپت‌های بیشتر: [پرامپت‌های فارسی](../prompts/prompts.fa.md) · [English prompts](../prompts/prompts.en.md).

## ۵. فایل‌ها کجا هستند

- پوشهٔ پروژه: `index.html` (خود ویدیو به شکل صفحهٔ وب)، `assets/` (رسانه‌ها)، `renders/` (فایل‌های MP4).
- دیدن و ویرایش در مرورگر: داخل پروژه `npx hyperframes preview`.
- رندر دوباره بعد از تغییر: `bash ~/nyxon-video-skill/scripts/render.sh . MyVideo`.

## ۶. به‌روزرسانی اسکیل

</div>

```bash
cd ~/nyxon-video-skill && git pull && bash scripts/doctor.sh
npx hyperframes skills update
```
