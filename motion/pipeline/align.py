"""ربط نص العرض بتوقيت صوت (تلاوة أو كلامك) على مستوى الحرف -> توقيت كل كلمة."""
import re, difflib, numpy as np
norm_ch = lambda s: re.sub(r"[^ء-ي]", "", re.sub(r"[ً-ٰٟۖ-ۭـ]", "", s)
    .replace("ٱ", "ا").replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي"))

def align(words, src, start=0.0, end=None):
    """words: كلمات العرض. src: [{'w','t0','t1'}] كلمات مسموعة. يرجّع [[t0,t1]] لكل كلمة عرض."""
    chars, ct = [], []
    for s in src:
        n = norm_ch(s["w"]) or ""
        for j, ch in enumerate(n):
            chars.append(ch); ct.append(s["t0"] + (s["t1"] - s["t0"]) * (j + .5) / len(n))
    dch, owner = [], []
    for i, w in enumerate(words):
        for ch in norm_ch(w): dch.append(ch); owner.append(i)
    known = {}
    if chars and dch:
        sm = difflib.SequenceMatcher(None, "".join(dch), "".join(chars), autojunk=False)
        for a, b, n in sm.get_matching_blocks():
            for k in range(n): known[a + k] = ct[b + k]
    t_end = end if end is not None else (src[-1]["t1"] if src else start + len(dch) * .08)
    xs = sorted(known); N = len(dch)
    if len(xs) < max(3, N * .25):          # الصوت ماتطابقش: توزيع نسبي بعدد الحروف
        per = [(owner.index(i) if i in owner else 0) for i in range(len(words))]
        tt = np.linspace(start, t_end, N + 1)
        ch_t = [(tt[k], tt[k + 1]) for k in range(N)]
    else:
        tt = np.interp(range(N), xs, [known[x] for x in xs])
        ch_t = [(tt[k], tt[min(k + 1, N - 1)]) for k in range(N)]
    out = []
    for i in range(len(words)):
        ks = [k for k in range(N) if owner[k] == i]
        out.append([float(ch_t[ks[0]][0]), float(ch_t[ks[-1]][1])] if ks else None)
    last = start                           # ملء الكلمات اللي بلا حروف (علامة نهاية الآية) وضمان الترتيب
    for i, o in enumerate(out):
        if o is None: o = [last, last + .35]
        o[0] = max(o[0], last); o[1] = max(o[1], o[0] + .12); out[i] = o; last = o[1]
    return out
