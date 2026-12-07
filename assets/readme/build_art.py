"""Build the README art (hero, pipeline, showcase) in English and Persian as self-contained SVGs.

Vazirmatn is subset to the characters used and embedded as WOFF2 (base64), and the showcase frames are embedded as
JPEG, so the SVGs render the same everywhere GitHub shows them.

    uv run --with fonttools --with brotli python -I assets/readme/build_art.py
"""
import base64, io, os
from fontTools import subset
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "fonts")
BG, MID, HI = "#090b14", "#11142a", "#1a1f3d"
LIGHT, ACC, CREAM, MUTED, LINE = "#a8b2ff", "#5b57e6", "#f3f0e8", "#9aa0c2", "#2a2f55"
GREEN, PINK, CYAN = "#3ddc97", "#ff7ab6", "#7ce7ff"
FF = "Vazirmatn, 'Segoe UI', Tahoma, sans-serif"

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

class SVG:
    def __init__(s, w, h, title, desc, lang):
        s.w, s.h, s.title, s.desc, s.lang, s.body, s.defs, s.chars, s.n = w, h, title, desc, lang, [], [], set(), 0
    def uid(s, p): s.n += 1; return f"{p}{s.n}"
    def add(s, x): s.body.append(x)
    def rect(s, x, y, w, h, r=0, fill="none", stroke=None, sw=1, op=1):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{st} opacity="{op}"/>')
    def text(s, x, y, t, size=16, fill=CREAM, weight=500, anchor="start", rtl=False, op=1, ls=0):
        s.chars |= set(t)
        if rtl: anchor = {"start": "end", "end": "start"}.get(anchor, anchor)   # callers say start=left, end=right
        d = ' direction="rtl" unicode-bidi="embed"' if rtl else ""
        s.add(f'<text x="{x}" y="{y}" font-family="{FF}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
              f'text-anchor="{anchor}" opacity="{op}"{d}{f" letter-spacing={chr(34)}{ls}{chr(34)}" if ls else ""}>{esc(t)}</text>')
    def image(s, x, y, w, h, path, r=10, stroke=LINE):
        cid = s.uid("c")
        s.defs.append(f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>')
        data = base64.b64encode(open(os.path.join(HERE, "frames", path), "rb").read()).decode()
        s.add(f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{cid})" href="data:image/jpeg;base64,{data}"/>')
        s.rect(x, y, w, h, r, stroke=stroke, sw=1.5)
    def pill(s, x, y, t, fill=HI, color=CREAM, size=14, rtl=False, anchor="start", weight=500, stroke=LINE):
        w = round(len(t) * size * (0.5 if rtl else 0.56) + 30)
        if anchor == "end": x -= w
        elif anchor == "middle": x -= w / 2
        s.rect(x, y, w, size + 18, (size + 18) / 2, fill=fill, stroke=stroke)
        s.text(x + w / 2, y + size + 4, t, size, color, weight, "middle", rtl)
        return w
    def render(s):
        css = font_css(s.chars)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}" role="img" '
                f'aria-labelledby="t d" xml:lang="{s.lang}"><title id="t">{esc(s.title)}</title><desc id="d">{esc(s.desc)}</desc>'
                f'<defs><style>{css}</style>'
                f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{MID}"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
                f'<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{ACC}" stop-opacity="0.55"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>'
                f'<linearGradient id="tg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CREAM}"/><stop offset="0.5" stop-color="{LIGHT}"/><stop offset="1" stop-color="#7d78ff"/></linearGradient>'
                f'<marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L9 5 L0 9 z" fill="{LIGHT}"/></marker>'
                + "".join(s.defs) + "</defs>" + "".join(s.body) + "</svg>")

def font_css(chars):
    out = []
    for weight, f in ((500, "Vazirmatn-Medium.ttf"), (700, "Vazirmatn-Bold.ttf"), (800, "Vazirmatn-ExtraBold.ttf")):
        opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["*"]; opts.name_IDs = []; opts.notdef_outline = True
        font = TTFont(os.path.join(FONTS, f))
        sub = subset.Subsetter(opts); sub.populate(text="".join(chars) + " ‌0123456789"); sub.subset(font)
        buf = io.BytesIO(); font.flavor = "woff2"; font.save(buf)
        out.append(f"@font-face{{font-family:'Vazirmatn';font-weight:{weight};src:url(data:font/woff2;base64,{base64.b64encode(buf.getvalue()).decode()}) format('woff2')}}")
    return "".join(out)

def frame_bg(s):
    s.rect(0, 0, s.w, s.h, 22, fill="url(#bg)")
    s.add(f'<ellipse cx="{s.w * 0.78}" cy="{s.h * 0.45}" rx="{s.w * 0.32}" ry="{s.h * 0.55}" fill="url(#glow)" opacity="0.55"/>')
    for i in range(36):   # deterministic star dust
        x = (i * 397) % s.w; y = (i * 211 + 37) % s.h; s.add(f'<circle cx="{x}" cy="{y}" r="{1 + i % 2}" fill="{LIGHT}" opacity="{0.10 + (i % 5) * 0.05:.2f}"/>')
    s.rect(1, 1, s.w - 2, s.h - 2, 22, stroke=LINE, sw=2)

# ---------------------------------------------------------------- hero
def hero(lang):
    fa = lang == "fa"
    T = {"pill": ("AI agent skill · HyperFrames + FFmpeg", "اسکیل ایجنت هوش مصنوعی · HyperFrames + FFmpeg"),
         "title": ("NYXON Video Skill", "اسکیل ویدیوی نیکسون"),
         "l1": ("Any video, any format, any topic —", "هر ویدیویی، در هر قالب و هر موضوعی —"),
         "l2": ("made and edited by your AI agent.", "ساخته و ادیت‌شده با ایجنت هوش مصنوعی."),
         "chips": (["Reels · TikTok · Shorts", "YouTube", "Motion graphics", "فارسی RTL"],
                   ["ریلز · تیک‌تاک · شورتس", "یوتیوب", "موشن گرافیک", "English + فارسی"]),
         "tl": ("edit.json  ·  beat-synced cut", "edit.json  ·  کات روی ضرب"),
         "cap": ("captions · music · end card", "زیرنویس · موزیک · کارت پایان")}
    g = lambda k: T[k][1 if fa else 0]
    s = SVG(1200, 470, "NYXON Video Skill", "An AI agent skill that makes and edits any video: reels, TikTok, Shorts, YouTube, motion graphics, in Persian and English.", lang)
    frame_bg(s)
    # text block (left for en, right for fa)
    if fa:
        X, A = 1140, "end"
        s.pill(X, 46, g("pill"), rtl=True, anchor="end", color=LIGHT, size=13)
        s.text(X, 168, g("title"), 50, "url(#tg)", 800, A, True)
        s.text(X, 222, g("l1"), 22, MUTED, 500, A, True); s.text(X, 256, g("l2"), 22, MUTED, 500, A, True)
        x = X
        for c in g("chips"): w = s.pill(x, 300, c, rtl=True, anchor="end", size=14); x -= w + 10
        px = 60
    else:
        X, A = 60, "start"
        s.pill(X, 46, g("pill"), color=LIGHT, size=13)
        s.text(X, 168, g("title"), 54, "url(#tg)", 800, A)
        s.text(X, 222, g("l1"), 22, MUTED, 500, A); s.text(X, 256, g("l2"), 22, MUTED, 500, A)
        x = X
        for c in g("chips"): w = s.pill(x, 300, c, size=14, rtl=("فارسی" in c)); x += w + 10
        px = 640
    # visual: a 16:9 screen + a 9:16 phone + a timeline
    s.add(f'<g transform="translate({px},0)">')
    s.rect(0, 70, 380, 214, 14, fill=HI, stroke=LINE, sw=2); s.image(8, 78, 364, 198, "h_paynyx.jpg", 9)
    s.rect(330, 40, 160, 284, 22, fill="#000", stroke=LIGHT, sw=2); s.image(338, 48, 144, 268, "v_photo1.jpg", 16, stroke="none")
    # timeline
    s.rect(0, 346, 500, 92, 14, fill="#0d1024", stroke=LINE, sw=1.5)
    cols = [ACC, "#7d78ff", LIGHT, ACC, "#7d78ff", LIGHT, ACC]
    x = 14
    for i, w in enumerate([64, 52, 80, 46, 70, 58, 90]):
        s.rect(x, 360, w - 4, 22, 5, fill=cols[i], op=0.85); x += w
    for i in range(70):   # waveform
        hgt = 3 + ((i * 37) % 17) * (0.9 if i % 9 else 1.4)
        s.rect(14 + i * 6.8, 404 - hgt / 2, 3.4, hgt, 1.5, fill=CYAN, op=0.55)
    s.add(f'<line x1="232" y1="352" x2="232" y2="432" stroke="{CREAM}" stroke-width="2"/><circle cx="232" cy="352" r="5" fill="{CREAM}"/>')
    s.text(486 if not fa else 14, 432, g("tl"), 12.5, MUTED, 500, "end" if not fa else "start", fa)
    s.add("</g>")
    s.text(X, 400 if True else 0, g("cap"), 15, LIGHT, 700, A, fa)
    s.text(X, 428, "reel 9:16 · feed 4:5 · square · YouTube 16:9 · 4K" if not fa else "ریلز ۹:۱۶ · پست ۴:۵ · مربع · یوتیوب ۱۶:۹ · 4K", 14, MUTED, 500, A, fa)
    return s.render()

# ---------------------------------------------------------------- pipeline
def pipeline(lang):
    fa = lang == "fa"
    steps = [("Your input", "clips · photos · a song", "a brief · a website"),
             ("Agent + skill", "looks at every clip,", "picks, writes edit.json"),
             ("Build", "ffmpeg cut + reframe,", "captions · music · titles"),
             ("Render", "HyperFrames:", "HTML + GSAP → MP4"),
             ("QA", "loudness · black frames", "contact sheet")]
    steps_fa = [("ورودی شما", "فیلم · عکس · آهنگ", "یک توضیح · یک سایت"),
                ("ایجنت + اسکیل", "همهٔ کلیپ‌ها را می‌بیند،", "انتخاب می‌کند، edit.json"),
                ("ساخت", "برش و قاب با ffmpeg،", "زیرنویس · موزیک · متن"),
                ("رندر", "HyperFrames:", "HTML + GSAP → MP4"),
                ("کنترل کیفیت", "بلندی صدا · فریم سیاه", "برگهٔ پیش‌نمایش")]
    S = steps_fa if fa else steps
    s = SVG(1200, 330, "How it works", "Your media or brief goes to the agent, which writes an edit list, builds, renders with HyperFrames and checks the result.", lang)
    frame_bg(s)
    s.text(600, 52, "How it works" if not fa else "چطور کار می‌کند", 24, CREAM, 800, "middle", fa)
    bw, gap, y = 196, 39, 90
    xs = [24 + i * (bw + gap) for i in range(5)]
    if fa: xs = xs[::-1]
    accents = [CYAN, LIGHT, "#7d78ff", PINK, GREEN]
    for i, (h, a, b) in enumerate(S):
        x = xs[i]
        s.rect(x, y, bw, 132, 16, fill=HI, stroke=LINE, sw=1.5)
        s.rect(x + 18, y + 18, 28, 4, 2, fill=accents[i]) if not fa else s.rect(x + bw - 46, y + 18, 28, 4, 2, fill=accents[i])
        s.text(x + bw / 2, y + 58, h, 19, CREAM, 800, "middle", fa)
        s.text(x + bw / 2, y + 88, a, 13.5, MUTED, 500, "middle", fa and not a.startswith("Hyper"))
        s.text(x + bw / 2, y + 110, b, 13.5, MUTED, 500, "middle", fa and "HTML" not in b)
        if i < 4:
            x1, x2 = (x + bw + 4, x + bw + gap - 4) if not fa else (x - 4, x - gap + 4)
            s.add(f'<line x1="{x1}" y1="{y + 66}" x2="{x2}" y2="{y + 66}" stroke="{LIGHT}" stroke-width="2" marker-end="url(#arr)"/>')
    outs = ["Reel", "TikTok", "Shorts", "Story", "4:5 feed", "Square", "YouTube 16:9", "4K", "Booth loop"]
    outs_fa = ["ریلز", "تیک‌تاک", "شورتس", "استوری", "پست ۴:۵", "مربع", "یوتیوب ۱۶:۹", "4K", "لوپ غرفه"]
    O = outs_fa if fa else outs
    widths = [round(len(o) * 13 * (0.5 if fa else 0.56) + 30) for o in O]
    total = sum(widths) + 10 * (len(O) - 1)
    x = 600 - total / 2 if not fa else 600 + total / 2
    for o, w in zip(O, widths):
        s.pill(x, 262, o, size=13, rtl=fa and o != "4K", anchor="end" if fa else "start", fill="#0d1024", color=LIGHT)
        x = x + w + 10 if not fa else x - w - 10
    return s.render()

# ---------------------------------------------------------------- showcase
def showcase(lang):
    fa = lang == "fa"
    s = SVG(1200, 860, "Made with this skill", "Frames from real videos made with this skill: event stories, photo reels, a 90-second booth loop and brand-neutral templates.", lang)
    frame_bg(s)
    s.text(600, 56, "Made with this skill" if not fa else "ساخته‌شده با همین اسکیل", 26, CREAM, 800, "middle", fa)
    s.text(600, 86, "frames from real renders" if not fa else "فریم‌هایی از رندرهای واقعی", 15, MUTED, 500, "middle", fa)
    V = [("v_expo.jpg", "Event story · 15 s", "استوری رویداد · ۱۵ ثانیه"), ("v_expo2.jpg", "Story with live footage", "استوری با فیلم واقعی"),
         ("v_photo1.jpg", "Photo reel · auto music", "ریلز از عکس · موزیک خودکار"), ("v_photo2.jpg", "Photo reel · Ken Burns", "ریلز از عکس · حرکت آرام"),
         ("v_story.jpg", "Story template · any brand", "قالب استوری · هر برندی")]
    w, h, gap = 200, 356, 30
    x0 = (1200 - (5 * w + 4 * gap)) / 2
    for i, (f, en, fa_) in enumerate(V if not fa else V[::-1]):
        x = x0 + i * (w + gap); s.image(x, 116, w, h, f, 14)
        s.text(x + w / 2, 116 + h + 28, fa_ if fa else en, 14, CREAM, 700, "middle", fa)
    H = [("h_paynyx.jpg", "Booth loop · 90 s, 16:9", "ویدیوی غرفه · ۹۰ ثانیه"), ("h_jobs.jpg", "Product scenes from data", "صحنه‌های محصول از داده"),
         ("h_wide.jpg", "16:9 template · loopable", "قالب ۱۶:۹ · قابل لوپ")]
    w2, h2, gap2 = 360, 202, 30
    x0 = (1200 - (3 * w2 + 2 * gap2)) / 2
    for i, (f, en, fa_) in enumerate(H if not fa else H[::-1]):
        x = x0 + i * (w2 + gap2); s.image(x, 540, w2, h2, f, 12)
        s.text(x + w2 / 2, 540 + h2 + 28, fa_ if fa else en, 14, CREAM, 700, "middle", fa)
    s.text(600, 832, "No third-party footage or ads — your media, generated music, your brand kit." if not fa else
           "بدون فیلم یا تبلیغ دیگران — رسانهٔ خودتان، موزیک ساخته‌شده، کیت برند خودتان.", 13.5, MUTED, 500, "middle", fa)
    return s.render()

for name, fn in (("hero", hero), ("pipeline", pipeline), ("showcase", showcase)):
    for lang in ("en", "fa"):
        p = os.path.join(HERE, f"{name}{'-fa' if lang == 'fa' else ''}.svg")
        open(p, "w", encoding="utf-8").write(fn(lang)); print(f"{p}  {os.path.getsize(p) // 1024} KB")
