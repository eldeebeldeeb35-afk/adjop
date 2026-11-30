"""رسم العناصر: RGBA فوق فريم. كل الحركة دوال زمن."""
import math, json, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[2]
S = json.load(open(ROOT / "motion/style.json"))
hexc = lambda h, a=255: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) + (a,)
COL = {"gold": hexc(S["gold"]), "cream": hexc(S["cream"]), "deep": hexc(S["goldDeep"])}
_fc = {}
def font(path, px):
    k = (path, px)
    if k not in _fc: _fc[k] = ImageFont.truetype(str(ROOT / path), px)
    return _fc[k]
ar = lambda s: s  # raqm في PIL بيشكّل العربي ويظبط الاتجاه
def pop(u):  # 0..1 -> overshoot easing
    u = max(0, min(1, u)); c = 1.7
    return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2

def text_layer(txt, px, color, glow=True):
    f = font(S["fontDisplay"], px); txt = ar(txt)
    b = f.getbbox(txt); w, h = b[2] - b[0] + 160, b[3] - b[1] + 160
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if glow:
        g = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(g).text((80 - b[0], 80 - b[1]), txt, font=f, fill=color[:3] + (200,))
        L = Image.alpha_composite(L, g.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(L)
    d.text((80 - b[0] + 4, 80 - b[1] + 6), txt, font=f, fill=(0, 0, 0, 150))
    d.text((80 - b[0], 80 - b[1]), txt, font=f, fill=color)
    return L

def paste_center(img, L, x, y, scale=1.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0: return
    if scale != 1: L = L.resize((max(1, int(L.width * scale)), max(1, int(L.height * scale))), Image.LANCZOS)
    if alpha < 1: L.putalpha(L.getchannel("A").point(lambda v: int(v * alpha)))
    img.alpha_composite(L, (int(x - L.width / 2), int(y - L.height / 2)))

def stars(img, x, y, t, n=14):  # شرارات ذهبية صغيرة حوالين العنصر وقت الظهور
    d = ImageDraw.Draw(img)
    for i in range(n):
        a = i * 2.399; r = 40 + 260 * min(1, t * 1.6) * (0.4 + (i % 5) / 6)
        al = max(0, 1 - t * 1.4)
        if al: d.ellipse((x + r * math.cos(a) - 3, y + r * math.sin(a) - 3, x + r * math.cos(a) + 3, y + r * math.sin(a) + 3), fill=COL["gold"][:3] + (int(230 * al),))

_cache = {}
def draw_cue(img, c, t):
    """img: RGBA بحجم الفريم. t: ثانية الفيديو."""
    if c["kind"] == "verse": return draw_verse(img, c, t)
    dt = t - c["t"]
    if dt < 0: return
    if c["kind"] == "card":  # آية/حديث: كارت سفلي بخط ذهبي رفيع
        if dt > c["dur"] + .5: return
        k = ("c", c["text"], c["src"])
        if k not in _cache:
            L = Image.new("RGBA", (1500, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
            d.rounded_rectangle((0, 0, 1499, 259), 18, fill=(13, 11, 9, 215), outline=COL["gold"], width=2)
            f = font(S["fontBody"], 54); w = f.getbbox(c["text"])[2]
            f = font(S["fontBody"], max(34, int(54 * min(1, 1360 / max(w, 1)))))
            d.text((750, 108), c["text"], font=f, fill=COL["gold"], anchor="mm")
            if c["src"]: d.text((750, 205), c["src"], font=font(S["fontBody"], 30), fill=COL["cream"], anchor="mm")
            _cache[k] = L
        a = min(1, dt / .4) * (max(0, 1 - (dt - c["dur"]) / .5) if dt > c["dur"] else 1)
        paste_center(img, _cache[k], 960, 900 + (1 - pop(dt / .6)) * 60, 1, a)
        return
    if c["kind"] == "word":
        if dt > c["dur"] + .35: return
        k = ("w", c["text"], c["color"])
        if k not in _cache: _cache[k] = text_layer(c["text"], 150, COL[c["color"]])
        out = max(0, 1 - (dt - c["dur"]) / .35) if dt > c["dur"] else 1
        fl = 6 * math.sin(dt * 2.2)  # طفو خفيف
        paste_center(img, _cache[k], c["x"], c["y"] + fl, pop(dt / .45), min(1, dt / .15) * out)
        if dt < .8: stars(img, c["x"], c["y"], dt)
    else:  # list: كل نقطة تظهر بعد التانية
        n = len(c["items"])
        for i, it in enumerate(c["items"]):
            di = dt - i * c["gap"]
            if di < 0: continue
            k = ("l", it)
            if k not in _cache: _cache[k] = text_layer(f"{it}  {i + 1}", 84, COL["cream"] if i % 2 else COL["gold"])
            paste_center(img, _cache[k], 1500, 260 + i * 150, pop(di / .5), min(1, di / .2))
            if di < .7: stars(img, 1500, 260 + i * 150, di, 8)


# ---------- آيات وأحاديث: نص كامل + مؤشر بيتحرك مع التلاوة ----------
QURAN_FONT = "motion/fonts/AmiriQuran.ttf"
AR_DIG = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

def display_words(items):
    """items: [{"n":رقم الآية|None,"text":...}] -> قائمة كلمات العرض (مع علامة نهاية الآية)."""
    out = []
    for it in items:
        out += [w for w in it["text"].replace("۞", "").split() if w]
        if it.get("n") is not None: out.append("۝" + str(it["n"]).translate(AR_DIG))
    return out

def layout_verse(words, width=1500, max_h=560, base=64, face=None):
    face = face or QURAN_FONT
    for px in range(base, 30, -2):
        f = font(face, px); sp = f.getlength(" ") * 1.1; lh = int(px * 1.95)
        lines, cur, x = [], [], 0
        for i, w in enumerate(words):
            wl = f.getlength(w)
            if cur and x + wl > width: lines.append(cur); cur, x = [], 0
            cur.append((i, w, wl)); x += wl + sp
        lines.append(cur)
        if len(lines) * lh <= max_h: break
    pos = {}
    for r, ln in enumerate(lines):
        tot = sum(wl for _, _, wl in ln) + sp * (len(ln) - 1); x = width / 2 + tot / 2   # RTL: نبدأ من اليمين
        for i, w, wl in ln:
            x -= wl; pos[i] = (x, r * lh + lh // 2, wl); x -= sp
    return {"px": px, "lh": lh, "pos": pos, "h": len(lines) * lh, "w": width, "face": face}

def _verse_panel(c):
    k = ("v", c["id"])
    if k in _cache: return _cache[k]
    face = c.get("face") or (QURAN_FONT if c.get("quran", True) else S["fontBody"])
    L = layout_verse(c["words"], face=face, base=c.get("base", 64), max_h=c.get("max_h", 560))
    _cache[k] = (L, face); return _cache[k]

def draw_verse(img, c, t):
    """c: {id, words, tim:[[t0,t1]..] مطلق, label, src, y, quran}"""
    t_in, t_end = c["tim"][0][0] - .9, c["tim"][-1][1] + 1.4
    if t < t_in or t > t_end + .6: return
    L, face = _verse_panel(c)
    pad, head = 70, 96
    pw, ph = L["w"] + pad * 2, L["h"] + head + pad + 30
    a = min(1, (t - t_in) / .5) * min(1, (t_end + .6 - t) / .6)
    P = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(P)
    d.rounded_rectangle((0, 0, pw - 1, ph - 1), 26, fill=(13, 11, 9, 226), outline=COL["gold"], width=2)
    hf = font(S["fontBody"], 34); d.text((pw / 2, 52), c.get("label", ""), font=hf, fill=COL["gold"], anchor="mm")
    d.line((pw / 2 - 90, 86, pw / 2 + 90, 86), fill=COL["deep"], width=2)
    f = font(face, L["px"]); ox, oy = pad, head
    cur = None
    for i, w in enumerate(c["words"]):
        x, y, wl = L["pos"][i]; t0, t1 = c["tim"][i]
        if t >= t1: col = COL["gold"]
        elif t >= t0: col = COL["cream"]; cur = (i, (t - t0) / max(t1 - t0, .05))
        else: col = COL["cream"][:3] + (95,)
        if i == (cur[0] if cur else -1):  # توهّج الكلمة الحالية
            g = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
            ImageDraw.Draw(g).text((ox + x, oy + y), w, font=f, fill=COL["gold"][:3] + (230,), anchor="lm")
            P = Image.alpha_composite(P, g.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(P)
        d.text((ox + x, oy + y), w, font=f, fill=col, anchor="lm")
    if cur:  # المؤشر: خط ذهبي ينزلق تحت الكلمة (من يمين الكلمة لشمالها)
        i, u = cur; x, y, wl = L["pos"][i]
        mx = ox + x + wl * (1 - u); my = oy + y + L["px"] * .62
        d.rounded_rectangle((ox + x, my - 3, ox + x + wl, my + 3), 3, fill=COL["deep"][:3] + (150,))
        d.rounded_rectangle((mx - 22, my - 5, mx + 22, my + 5), 5, fill=COL["gold"])
    if c.get("src"): d.text((pw / 2, ph - 34), c["src"], font=font(S["fontBody"], 28), fill=COL["sand"] if "sand" in COL else COL["cream"][:3] + (170,), anchor="mm")
    paste_center(img, P, S["size"][0] / 2, c.get("y", S["size"][1] / 2) + (1 - min(1, (t - t_in) / .6)) * 40, 1, a)
