"""analysis.json + triggers -> cues.json (متى وفين يظهر كل عنصر)
python motion/pipeline/cues.py motion/episodes/02/episode.json"""
import json, sys, pathlib, re
ep = json.load(open(sys.argv[1])); d = pathlib.Path(sys.argv[1]).parent
A = json.load(open(d / "analysis.json")); W, H = A["size"]
norm = lambda s: re.sub(r"[ًٌٍَُِّْــ،.؟!,]", "", s).replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ة", "ه")
words = A["words"]; toks = [norm(w["w"]) for w in words]

def pose_at(t):
    return min(A["frames"], key=lambda f: abs(f["t"] - t)) if A["frames"] else None

def raised_hand(f):
    """اليد المرفوعة = المعصم أعلى من الكتف. ترجع (x,y) بالبكسل أو None."""
    if not f: return None
    best = None
    for w, s in (("lw", "ls"), ("rw", "rs")):
        if f[w][2] > .5 and f[w][1] < f[s][1] + .02:           # y أصغر = أعلى
            if best is None or f[w][1] < best[1]: best = (f[w][0], f[w][1])
    return (best[0] * W, best[1] * H) if best else None

cues = []
for tr in ep["triggers"]:
    for ph in tr["words"]:
        pt = [norm(x) for x in ph.split()]
        for i in range(len(toks) - len(pt) + 1):
            if toks[i:i + len(pt)] != pt: continue
            t0, t1 = words[i]["t0"], words[i + len(pt) - 1]["t1"]
            hand = raised_hand(pose_at(t0))
            if "card" in tr:
                cues.append({"kind": "card", "t": t0, "dur": tr.get("dur", 6), "text": tr["card"], "src": tr.get("src", "")})
            elif "list" in tr:
                cues.append({"kind": "list", "t": t0, "items": tr["list"], "gap": tr.get("gap", 1.6)})
            else:
                x, y = hand if hand else (W * (.72 if tr["side"] == "right" else .28), H * .3)
                cues.append({"kind": "word", "t": t0, "dur": max(1.4, t1 - t0 + .9), "text": tr["text"],
                             "x": x, "y": max(120, y - 90), "color": tr.get("color", "gold"), "hand": bool(hand)})
cues.sort(key=lambda c: c["t"])
json.dump(cues, open(d / "cues.json", "w"), ensure_ascii=False, indent=1)
print(len(cues), "cues (راجعها وعدّل يدويًا لو لزم)")
