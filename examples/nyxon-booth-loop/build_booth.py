"""Build videos/nyxon-booth-loop/index.html from tools/booth.template.html."""
import re

root = "/Users/emad/Documents/GitHub/video-edit"
proj = f"{root}/videos/nyxon-booth-loop"
tpl = open(f"{root}/tools/booth.template.html").read()

# ---------- logo (main copy keeps letter ids; HUD copy is id-free) ----------
svg = open(f"{proj}/assets/brand/nyxon-logo-dark-mode.svg").read()
inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
logo_main = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1139 249.75" role="img" aria-label="nyxon">{inner}</svg>'
inner_hud = re.sub(r'\s(id|class|data-char)="[^"]*"', "", inner)
logo_hud = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1139 249.75" role="img" aria-label="nyxon">{inner_hud}</svg>'
# shards need a class for GSAP stagger
logo_main = re.sub(r'(id="letter-x-\d")', r'\1 class="shard"', logo_main)

# ---------- QR ----------
qr = open(f"{proj}/assets/brand/qr.svg").read()
qr_inner = re.search(r"<svg[^>]*>(.*)</svg>", qr, re.S).group(1)
qr_inner = re.sub(r'\sid="[^"]*"', "", qr_inner).replace('fill="#ffffff"', 'fill="#f3f0e8"').replace('fill="#000000"', 'fill="#090b14"')
qr_svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 25 25" shape-rendering="crispEdges">{qr_inner}</svg>'

FA = "۰۱۲۳۴۵۶۷۸۹"
fa = lambda n: "".join(FA[int(c)] for c in str(n))

PROJECTS = [
    ("KasbBook", "حسابداری در پیام‌رسان · بتا"),
    ("GymCore", "مدیریت مربی، کلاس و حضور"),
    ("FreeFire-hub", "فروشگاه بازی در تلگرام"),
    ("AGZ-Time-Tracker", "عملیات و گزارش تیم پشتیبانی"),
    ("Claude Switcher", "ابزار توسعه‌دهنده"),
    ("Downloading-Bot", "اتوماسیون دریافت رسانه"),
]
projects = "\n".join(
    f'<div class="proj glass"><div class="mono">{n[0]}</div><div><div class="nm">{n}</div><div class="ct">{c}</div></div></div>' for n, c in PROJECTS
)

JOBS = [
    ("طلافروشی", "قیمت لحظه‌ای در ربات تلگرام و بله"),
    ("آرایشگاه", "نوبت‌دهی آنلاین، حتی ساعت ۱۲ شب"),
    ("املاک", "تماسی که قبل از شما غربال می‌شود"),
    ("کلینیک دندان‌پزشکی", "جواب «لمینت چنده؟» بدون منشی"),
    ("کتاب‌فروشی", "از «این کتاب رو دارید؟» تا شلوغی مهر"),
    ("نمایشگاه خودرو", "قیمت به‌روز و خریدار جدی"),
    ("موبایل‌فروشی", "معاوضه از روی عکس و پیگیری تعمیر"),
    ("بوتیک پوشاک", "پرو مجازی و پیام هدفمند"),
    ("مربی باشگاه", "حضور، برنامهٔ تمرین و یادآوری تمدید"),
    ("لوازم یدکی", "شناسایی قطعه با عکس و هشدار موجودی"),
]
GAP = 300
covers = "\n".join(
    f'<div class="cover" style="left:{(9-k)*GAP}px;"><img src="assets/jobs/day{k+1}.jpg" alt="" /><div class="day">روز {fa(k+1)}</div></div>' for k in range(10)
)
caps = "\n".join(
    f'<div class="jcap"><em>روز {fa(k+1)}</em><b>{j}</b><span>— {d}</span></div>' for k, (j, d) in enumerate(JOBS)
)

out = (tpl.replace("{{LOGO_MAIN}}", logo_main).replace("{{LOGO_HUD}}", logo_hud).replace("{{QR}}", qr_svg)
       .replace("{{PROJECTS}}", projects)
       .replace("{{COVERS}}", covers).replace("{{JOB_CAPS}}", caps))
assert "{{" not in out, re.findall(r"\{\{\w+\}\}", out)
open(f"{proj}/index.html", "w").write(out)
print("built", len(out))
