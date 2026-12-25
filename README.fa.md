<div dir="rtl">

<p align="center">
  <img src="./assets/readme/hero-fa.svg" width="100%" alt="اسکیل ویدیوی نیکسون: هر ویدیویی، در هر قالب و هر موضوعی، ساخته و ادیت‌شده با ایجنت هوش مصنوعی">
</p>

<h1 align="center">اسکیل ویدیوی نیکسون</h1>

<p align="center">
  اسکیل تولید ویدیو برای Claude Code و بقیهٔ ایجنت‌های هوش مصنوعی:<br>
  یک توضیح، یک پوشه فیلم یا یک ضبط بدهید و ریلز، شورتس، قسمت یوتیوب یا موشن گرافیک تمام‌شده تحویل بگیرید.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.2.0-a8b2ff?style=flat-square&labelColor=161a33" alt="نسخهٔ 1.2.0">
  <img src="https://img.shields.io/badge/Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20any%20agent-a8b2ff?style=flat-square&labelColor=161a33" alt="Claude Code، Codex و هر ایجنتی">
  <img src="https://img.shields.io/badge/engine-HyperFrames%20%2B%20FFmpeg-7d78ff?style=flat-square&labelColor=161a33" alt="موتور: HyperFrames و FFmpeg">
  <img src="https://img.shields.io/badge/language-English%20%C2%B7%20%D9%81%D8%A7%D8%B1%D8%B3%DB%8C-3ddc97?style=flat-square&labelColor=161a33" alt="فارسی و انگلیسی">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-f3f0e8?style=flat-square&labelColor=161a33" alt="لایسنس MIT"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>فارسی</b>
</p>

<p align="center">
  <a href="#what">این چیست</a> ·
  <a href="#make">چه می‌سازد</a> ·
  <a href="#how">چطور کار می‌کند</a> ·
  <a href="#showcase">نمونه‌ها</a> ·
  <a href="#start">شروع سریع</a> ·
  <a href="#prompts">پرامپت‌ها</a> ·
  <a href="#footage">ادیت فیلم‌های خودتان</a> ·
  <a href="#needs">چه چیزهایی نصب می‌کند</a> ·
  <a href="#tools">ابزارها و منابع</a> ·
  <a href="#map">چه چیزی کجاست</a> ·
  <a href="#license">لایسنس</a>
</p>

> **استفاده، تغییر و اشتراک‌گذاری آزاد است**، با [لایسنس MIT](LICENSE). سبک‌ها همان‌هایی‌اند که تیم نیکسون واقعاً با
> آن‌ها کار می‌کند؛ کیت برند خودتان را جایش بگذارید.

## <a name="what"></a>این چیست

ساختن یک ویدیوی کوتاه خوب یعنی ده‌ها ابزار و صدها تصمیم کوچک: کدام ثانیه از کدام کلیپ، کجا روی موزیک کات بخورد،
زیرنویس چقدر بزرگ باشد، صدا چقدر بلند، متن زیر دکمه‌های اینستاگرام نرود.

**اسکیل ویدیوی نیکسون** همهٔ این دانش را به‌اضافهٔ اسکریپت‌های اجرایش به ایجنت شما می‌دهد. شما حرف می‌زنید؛ ایجنت
فیلم‌ها را می‌بیند، تایم‌لاین می‌نویسد، می‌سازد، MP4 رندر می‌کند، کیفیت را چک می‌کند (بلندی صدا، فریم سیاه، و یک
برگهٔ پیش‌نمایش که واقعاً نگاهش می‌کند) و دقیقاً همان چیزی را عوض می‌کند که خواسته‌اید. شبیه ویرایشگرهای آنلاین مثل
ChatCut کار می‌کند، اما **روی سیستم خودتان، با کیت برند خودتان، فارسی یا انگلیسی، و فیلم‌هایتان روی سیستم خودتان می‌ماند**.
فقط یک قدم اختیاری، نظر دوم از GPT، سؤال و برگهٔ پیش‌نمایش را با ورود Codex خودتان برای OpenAI می‌فرستد.

به هیچ برند یا موضوع خاصی محدود نیست: رنگ، لوگو، فونت و آیدی‌ها در **کیت‌های برند** قابل‌تعویض هستند. در پشت صحنه از
[HyperFrames](https://github.com/heygen-com/hyperframes) (HTML و GSAP که فریم‌به‌فریم دقیق به ویدیو تبدیل می‌شود)،
FFmpeg، Whisper و چند ابزار کوچک پایتون و Node استفاده می‌کند که همه با یک اسکریپت نصب می‌شوند.

## <a name="make"></a>چه می‌سازد

| | |
| --- | --- |
| **از فیلم‌های شما** | ریلز و استوری اینستاگرام، تیک‌تاک، یوتیوب شورتس، ریکپ رویداد، قبل/بعد، ریلز از عکس با حرکت آرام، تبدیل استوری‌ها به ریلز. کات روی ضرب، رنگ یکدست بین فیلم گوشی و پهپاد و دوربین، زیرنویس، عنوان، کارت پایانی. |
| **از یک ضبط** | قسمت یوتیوب، پادکست، مصاحبه، ویدیوی صحبتی، آموزش: حذف خودکار مکث‌ها و «اِم»ها از روی متن، زوم برای پنهان کردن جامپ‌کات، زیرنویس کلمه‌به‌کلمه، اسم و سمت پایین تصویر، کارت فصل‌ها، و شورتس از دل نسخهٔ بلند. |
| **از یک توضیح** | معرفی محصول، ویدیوی توضیحی، تبلیغ و آفر، دعوت‌نامهٔ رویداد، ویدیوی آمار و نمودار، تایپوگرافی متحرک، لیریک ویدیو، اینتروی لوگو، نمایش سایت، ویدیوی لوپ ۶۰ تا ۹۰ ثانیه‌ای غرفه. |
| **هر اندازه‌ای** | ۹:۱۶، ۴:۵، ۱:۱، ۱۶:۹، 4K، سینمایی، دیوار LED (هر `[W, H]`). یک لیست ادیت در چند قالب دوباره ساخته می‌شود. |
| **هر زبانی** | فارسی درست و اصولی (راست‌به‌چپ، وزیرمتن، اعداد فارسی، نیم‌فاصله، خطوط دوزبانه) و انگلیسی. |

ساختار، ریتم و اعداد هر نوع ویدیو در [references/video-types.md](references/video-types.md) آمده است.

## <a name="how"></a>چطور کار می‌کند

<p align="center">
  <img src="./assets/readme/pipeline-fa.svg" width="100%" alt="ورودی شما به ایجنت و اسکیل می‌رسد، با ffmpeg ساخته، با HyperFrames رندر و کیفیتش کنترل می‌شود؛ خروجی ریلز، تیک‌تاک، شورتس، استوری، پست، مربع، یوتیوب، 4K و لوپ غرفه">
</p>

- **اول ببین، بعد ببُر.** از هر کلیپ یک برگهٔ فریم‌های زمان‌دار ساخته می‌شود؛ ایجنت لحظه‌ها را از روی چیزی که می‌بیند انتخاب می‌کند، نه حدسی.
- **یک تایم‌لاین نوشته‌شده.** ادیت فیلم در `edit.json` است؛ هر اصلاحیه («کوتاه‌تر»، «کلیپ سوم را بردار»، «عنوان بزرگ‌تر») یک تغییر کوچک و قابل‌بررسی در آن است و بعد ساخت دوباره.
- **رندر قطعی و تکرارپذیر.** یک تایم‌لاین GSAP متوقف، تصادفی‌بودن با seed ثابت، فقط فایل‌های محلی: هر بار همان ویدیو، حتی بدون اینترنت.
- **قبل از اینکه ببینید، چک شده.** `qa.sh` طول، فریم سیاه، سکوت و بلندی صدا (حدود ‎−16 LUFS) را می‌سنجد و یک برگهٔ ۱۲ فریمی می‌سازد که ایجنت قبل از گفتن «تمام شد» بازش می‌کند.

## <a name="showcase"></a>نمونه‌ها

<p align="center">
  <img src="./assets/readme/showcase-fa.svg" width="100%" alt="فریم‌هایی از ویدیوهای واقعی ساخته‌شده با این اسکیل: استوری رویداد، استوری با فیلم واقعی، دو ریلز از عکس، قالب استوری، ویدیوی ۹۰ ثانیه‌ای غرفه، صحنه‌های محصول و قالب ۱۶:۹">
</p>

## <a name="styles"></a>سبک‌های نیکسون

نُه «مدل ادیت» که برای پیج اینستاگرام نیکسون ساخته و منتشر شد، به‌صورت دستورالعمل نگه داشته شده‌اند تا «مثل قبلی‌ها بساز» درست کار کند:

| سبک | نمونه | طول |
| --- | --- | --- |
| ریلز توضیحی با دیاگرام | لودبالانسر، CDN، DNS، Rate Limit، کدهای HTTP، دیتابیس ۱ میلیارد ردیف | ۳۰ تا ۴۶ ثانیه |
| حلقه‌ی کوتاه الگوریتم/مفهوم | تشخیص حلقه، مدل OSI، ۱۵ مفهوم شبکه، Batch یا Stream | ۱۰ تا ۲۲ ثانیه |
| ویدیوی بدون چهره با صدای خودتان | «داکر به زبان ساده» — مسکات و کپشن کلمه‌به‌کلمه | ۶۵ ثانیه |
| صحبتی ↔ صحنه‌های تمام‌صفحه | سری «۱۰ روز ۱۰ شغل» روز ۱ تا ۵ | ۶۰ تا ۹۲ ثانیه |
| صحبتی + کارت‌های روی تصویر | سری «۱۰ روز ۱۰ شغل» روز ۶ تا ۱۰ | ۶۳ تا ۷۰ ثانیه |
| مونتاژ ضرب‌دار (unzoom) | ریلز unzoom دفتر و باشگاه | ۶ تا ۹ ثانیه |
| پست ترنزیشن استروبی | ریلز نمونه‌کارها | ۷.۶ ثانیه |
| پرومو برند | تخته‌ی خدمات، ۳۰ سال وب، روش غلط/درست | ۲۰ تا ۵۱ ثانیه |
| لوگو روی ویدیو و نسخه‌ی زبان دیگر | لوگو و سایت روی ویدیوی آماده، تیزر ترکی | هر طولی |

دستورها: [`references/house-styles.md`](references/house-styles.md) · قانون‌هایی که از بازخورد تیم آمده:
[`references/owner-preferences.md`](references/owner-preferences.md) · ساختن نسخه‌ی خودمان از ریلز دیگران:
[`references/reference-remake.md`](references/reference-remake.md). قالب‌های جدید: `new-project.sh <dir> explainer` و
`new-project.sh <dir> talking-head`.

## <a name="start"></a>شروع سریع

**۱. گرفتن اسکیل:**

</div>

```bash
git clone https://github.com/nyxon-tech/nyxon-video-skill.git ~/nyxon-video-skill
```

<div dir="rtl">

**۲. نصب همه‌چیز** (Node 22 به بالا، FFmpeg، پایتون، uv، کروم بدون رابط، اسکیل‌های HyperFrames، وزیرمتن) و وصل کردن اسکیل به Claude Code:

</div>

```bash
bash ~/nyxon-video-skill/scripts/install-macos.sh      # یا install-linux.sh
```
```powershell
powershell -ExecutionPolicy Bypass -File $HOME\nyxon-video-skill\scripts\install-windows.ps1
```

<div dir="rtl">

**۳. بررسی:**

</div>

```bash
bash ~/nyxon-video-skill/scripts/doctor.sh
```

<div dir="rtl">

**۴. درخواست** از Claude Code، در هر پوشه‌ای:

</div>

```text
با اسکیل nyxon-video از کلیپ‌های پوشهٔ ~/Desktop/opening یک ریلز ۲۰ ثانیه‌ای بساز،
روی ضرب کات بزن، متن قلاب «شعبهٔ دوم ما باز شد»، لوگو در آخر.
```

<div dir="rtl">

کاملاً تازه‌کار هستید؟ [راهنمای شروع از صفر](docs/getting-started.fa.md) را قدم‌به‌قدم دنبال کنید
([English](docs/getting-started.md)). ایجنت‌های دیگر (Codex، Cursor و …): به [`SKILL.md`](SKILL.md) اشاره کنید؛ فقط
مارک‌داون و اسکریپت است.

## <a name="prompts"></a>پرامپت‌ها

</div>

```text
ویدیوی ~/Desktop/talk.mov را برای تیک‌تاک ادیت کن: مکث‌ها و «اِم»ها حذف، یک در میان زوم، زیرنویس، حداکثر ۶۰ ثانیه.
ویدیوی ~/Desktop/episode12.mp4 را برای یوتیوب ادیت کن: فصل‌بندی، زیرنویس، اسم من پایین تصویر، کارت سابسکرایب.
از این ۱۰ عکس یک ریلز ۱۵ ثانیه‌ای بساز، اسم و قیمت هر غذا روی عکس، موزیک آرام، آدرس در آخر.
از این پادکست ۴۰ دقیقه‌ای سه شورتس ۳۰ تا ۴۵ ثانیه‌ای عمودی با زیرنویس دربیاور.
یک ویدیوی معرفی ۲۰ ثانیه‌ای ۹:۱۶ برای اپ ما: مشکل ← راه‌حل ← ۳ ویژگی ← «رایگان امتحان کنید». از سایت ما اسکرین‌شات بگیر.
یک ویدیوی لوپ ۶۰ ثانیه‌ای برای تلویزیون غرفه: معرفی شرکت، ۴ محصول، شماره و QR.
```

<div dir="rtl">

کتابخانهٔ کامل پرامپت‌ها، دسته‌بندی‌شده بر اساس نوع ویدیو و صنف، همراه با جمله‌های اصلاحیه:
**[prompts/prompts.fa.md](prompts/prompts.fa.md)** · **[prompts/prompts.en.md](prompts/prompts.en.md)**.

## <a name="footage"></a>ادیت فیلم‌های خودتان

</div>

```bash
python3 -I scripts/ingest.py ~/Desktop/footage work/manifest.json --scenes          # برگهٔ فریم برای هر کلیپ
uv run --with librosa python -I scripts/beats.py song.mp3 work/beats.json             # نقاط کات روی ضرب
uv run --with faster-whisper python -I scripts/transcribe.py talk.mp4 work/talk.words.json --lang fa
python3 -I scripts/autocut.py work/talk.words.json talk.mp4 work/edit.json --format youtube   # حذف مکث‌ها
uv run --with pillow --with pillow-heif python -I scripts/build_edit.py work/edit.json ~/videos/my-reel
bash scripts/render.sh ~/videos/my-reel My-Reel                                       # رندر و کنترل کیفیت
```

<div dir="rtl">

فیلم‌های HEVC آیفون، 4K، ۶۰ فریم، چرخیده و عکس‌های HEIC خودکار تبدیل می‌شوند؛ فایل‌های اصلی هیچ‌وقت دست نمی‌خورند.
همهٔ کلیدهای `edit.json` در [references/footage-editing.md](references/footage-editing.md) توضیح داده شده‌اند.

## <a name="needs"></a>چه چیزهایی نصب می‌کند

| نیاز | برای چه | نصب با |
| --- | --- | --- |
| [Node.js 22.19+](https://nodejs.org) | خط فرمان HyperFrames و اسکریپت‌های ضبط | نصب‌کننده‌ها |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) با libx264 و libmp3lame | برش، قاب، رنگ، میکس، کنترل کیفیت | نصب‌کننده‌ها |
| پایتون ۳ و [uv](https://github.com/astral-sh/uv) | ورود فیلم، سازندهٔ ادیت، موزیک، ضرب، زیرنویس — کتابخانه‌ها هنگام نیاز | نصب‌کننده‌ها |
| [HyperFrames](https://github.com/heygen-com/hyperframes) و اسکیل‌هایش | موتور رندر و راهنمایش | نصب‌کننده‌ها |
| [GSAP](https://github.com/greensock/GSAP) نسخهٔ 3.14 | تایم‌لاین انیمیشن — **داخل** `assets/vendor/` | از قبل هست |
| [وزیرمتن](https://github.com/rastikerdar/vazirmatn) | فونت فارسی و لاتین — **داخل** `assets/fonts/` (OFL) | از قبل هست |
| کروم بدون رابط و [puppeteer-core](https://github.com/puppeteer/puppeteer) | رندر جایگزین، اسکرین‌شات، ضبط WebGL زنده | نصب‌کننده‌ها |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) · [librosa](https://github.com/librosa/librosa) · Pillow | زیرنویس و حذف مکث · تشخیص ضرب · عکس و HEIC | `uv run --with …` در اولین استفاده |
| اختیاری: [Codex CLI](https://github.com/openai/codex) واردشده | نظر و نقد GPT دربارهٔ طرح (`scripts/gpt.mjs`)؛ بدون آن، ایجنت خودش برگهٔ پیش‌نمایش را نقد می‌کند | خودتان: اپ دسکتاپ ChatGPT یا `npm i -g @openai/codex`، بعد `codex login` |
| گیت و [GitHub CLI](https://cli.github.com) | گرفتن و به‌روزرسانی اسکیل | نصب‌کننده‌ها |

`scripts/doctor.sh` همهٔ این‌ها را فقط‌خواندنی بررسی می‌کند و برای هر کمبود، دستور رفعش را می‌نویسد.

## <a name="tools"></a>ابزارها و منابع

اسکیل می‌داند کِی باید سراغ ابزار دیگری برود. [references/tools-and-tech.md](references/tools-and-tech.md) فهرست
بررسی‌شدهٔ **بیش از ۱۰۰ ابزار** است، هر کدام با لینک و اینکه کِی به کار می‌آید:

| | |
| --- | --- |
| **موتورهای ویدیو با کد** | HyperFrames، Remotion (و اسکیل‌هایش)، Motion Canvas، Revideo، Manim، Theatre.js، Blender |
| **کتابخانه‌های انیمیشن** | GSAP، Lottie، Rive، three.js، PixiJS، p5.js، anime.js، Motion |
| **ویرایشگرهای هوش مصنوعی کلیکی** | ChatCut، CapCut، Descript، Opus Clip، Canva — و جایی که این اسکیل همان کار را محلی انجام می‌دهد |
| **فیلم و پایپ‌لاین** | FFmpeg، MoviePy، editly، LosslessCut، PySceneDetect، OBS، Kdenlive، Shotcut، DaVinci Resolve |
| **گفتار، صدا، موزیک** | faster-whisper، whisper.cpp، WhisperX · ElevenLabs، Piper، Kokoro، F5-TTS · Suno، Udio، Lyria، Stable Audio، MusicGen |
| **ویدیو، تصویر و آواتار هوش مصنوعی** | Veo، Runway، Kling، Luma، Pika، Seedance، Hailuo · Wan، LTX-Video، HunyuanVideo · ComfyUI · FLUX · HeyGen، Synthesia، LivePortrait · Real-ESRGAN، rembg، RIFE |
| **اسکیل‌ها و لیست‌های ایجنت** | اسکیل‌های HyperFrames و Remotion، OpenMontage، agent-video-toolkit، اسکیل‌های موشن گرافیک، anthropics/skills، awesome-claude-code |
| **منابع رایگان** | Pexels، Pixabay، Unsplash، Mixkit، Freesound، Coverr، Lucide، Tabler، Simple Icons، Google Fonts |

درس‌های تولید از اسکیل‌های HyperFrames (گروه‌بندی زیرنویس، ترنزیشن‌ها، اعداد حرکت و میکس) در
[references/craft.md](references/craft.md) جمع شده‌اند.

## <a name="map"></a>چه چیزی کجاست

| مسیر | چیست |
| --- | --- |
| [`SKILL.md`](SKILL.md) | نقطهٔ ورود ایجنت: مسیریابی، بریف، ساخت، چک، تحویل، قوانین. |
| [`references/`](references/README.md) | سبک‌های نیکسون (۹ دستور در `styles/`)، قانون‌های بازخورد تیم، ریمیک رفرنس، ویدیوی تبلیغاتی، GPT به‌عنوان کارگردان دوم، ChatCut، نور آیفون (HDR)، تحویل اینستاگرام، انواع ویدیو، ادیت فیلم، موشن گرافیک، اعداد حرفه‌ای، قالب‌ها، فارسی، صدا، ضبط، رندر و کنترل کیفیت، اصلاحیه، کیت برند، عیب‌یابی، فهرست ابزارها. |
| [`scripts/`](scripts) | دکتر، نصب‌کننده‌ها، ساخت پروژه، ورود فیلم، ضرب، زیرنویس، حذف مکث، سازندهٔ ادیت، موزیک، مسترینگ، اسکرین‌شات، پرسیدن از GPT، ضبط WebGL، رندر، کنترل کیفیت، موزیک داستانی، مسترینگ ‎-14 LUFS، چک safe zone، ریمیکس صدا؛ پوشهٔ [`reel-kit/`](scripts/reel-kit) برای ویدیوی صحبتی، نور آیفون و ChatCut. |
| [`templates/`](templates) | قالب‌های `story-9x16` (۱۵ ثانیه)، `landscape-16x9` (۲۰ ثانیه، قابل لوپ)، `explainer-reel-9x16` (سبک ریلز توضیحی) و `talking-head-overlay` (لایهٔ شفاف سری صحبتی). |
| [`components/`](components) | اوترو مونتاژ X، روایت کلمه‌به‌کلمه و کپشن کارائوکه. |
| [`brands/`](brands) | کیت‌های برند: `neutral` و `nyxon`. برای مشتری جدید یکی را کپی کنید. |
| [`prompts/`](prompts) | پرامپت‌های آماده فارسی و انگلیسی. |
| [`examples/`](examples) | دو پروژهٔ واقعی نیکسون: استوری ۱۵ ثانیه‌ای نمایشگاه و ویدیوی لوپ ۹۰ ثانیه‌ای غرفه. |
| [`docs/`](docs) | راهنمای تازه‌کارها (فارسی و انگلیسی). |
| [`assets/`](assets) | وزیرمتن (OFL)، GSAP، تصاویر ردمی و سازنده‌اش. |

### قوانین کار

۱. فایل‌های اصلی کاربر هیچ‌وقت تغییر نمی‌کنند؛ همه‌چیز داخل پروژه برش می‌خورد.
۲. فقط رسانهٔ خود کاربر، موزیک ساخته‌شده یا منابع دارای مجوز. بدون لوگو یا تبلیغ دیگران مگر خواسته شده باشد؛ دانلود نکردن از جایی که اجازه نمی‌دهد؛ هیچ‌وقت دور زدن کپچا.
۳. اصلاحیه فقط همان چیزی را عوض می‌کند که خواسته شده.
۴. قبل از «تمام شد»، برگهٔ پیش‌نمایش دیده می‌شود و هر هشدار کنترل کیفیت گزارش می‌شود.

## <a name="license"></a>لایسنس

[لایسنس MIT](LICENSE)، © ۲۰۲۶ نیکسون: استفاده کنید، تغییر دهید و به اشتراک بگذارید، حتی در کار پولی؛ فقط متن کپی‌رایت را نگه دارید.

بخش‌هایی که کار دیگران است لایسنس خودش را دارد و در [`THIRD_PARTY.md`](THIRD_PARTY.md) آمده است: وزیرمتن، GSAP و
HyperFrames. نام و لوگوی نیکسون (`brands/nyxon/`) جزو این لایسنس نیست؛ روی ویدیوهایتان کیت برند خودتان را بگذارید.

---

<p align="center">
  <a href="https://nyxon.tech"><img src="./assets/readme/built-by-nyxon-fa.svg" width="250" alt="ساخته‌شده توسط نیکسون"></a>
</p>

</div>
