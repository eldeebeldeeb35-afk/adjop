"""تركيب: B-roll (خلف) + الشخص بعد الماسك + العناصر (قدّام) -> mp4 1080p بصوت الأصل.
python motion/pipeline/render.py motion/episodes/02/episode.json [--pad 1.5] [--full]
الافتراضي: يرندر بس نوافذ الـcues (وقت rembg طويل). --full للحلقة كلها."""
import json, sys, pathlib, subprocess, cv2, numpy as np
from PIL import Image
from rembg import new_session, remove
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import overlay

epf = pathlib.Path(sys.argv[1]); ep = json.load(open(epf)); d = epf.parent
cues = json.load(open(d / "cues.json")); pad = float(sys.argv[sys.argv.index("--pad") + 1]) if "--pad" in sys.argv else 1.5
(W, H), fps = overlay.S["size"], overlay.S["fps"]
sess = new_session("u2net_human_seg")
cap = cv2.VideoCapture(ep["video"]); vfps = cap.get(cv2.CAP_PROP_FPS); total = cap.get(cv2.CAP_PROP_FRAME_COUNT) / vfps

def end(c):
    if c["kind"] == "verse": return c["tim"][-1][1] + 2
    return c["t"] + (c["dur"] if c["kind"] in ("word", "card") else c["gap"] * len(c["items"]) + 1.5)
wins = [(0, total)] if "--full" in sys.argv else []
if not wins:
    for c in cues:
        a, b = max(0, c["t"] - pad), min(total, end(c) + pad)
        if wins and a <= wins[-1][1]: wins[-1] = (wins[-1][0], max(b, wins[-1][1]))
        else: wins.append((a, b))

brolls = [(b, cv2.VideoCapture(str(d / "broll" / b["file"]))) for b in ep["broll"]["clips"] if (d / "broll" / b["file"]).exists()]
def broll_frame(t):
    for b, bc in brolls:
        if b["from"] <= t <= b["to"]:
            bc.set(cv2.CAP_PROP_POS_MSEC, (t - b["from"]) * 1000); ok, f = bc.read()
            if ok: return Image.fromarray(cv2.cvtColor(cv2.resize(f, (W, H)), cv2.COLOR_BGR2RGB)).convert("RGBA")
    return None
bg0 = Image.new("RGBA", (W, H), overlay.hexc(overlay.S["ink"]))

(d / "out").mkdir(exist_ok=True)
for n, (a, b) in enumerate(wins):
    name = d / "out" / f"seg{n:02d}_{a:.1f}-{b:.1f}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                           "-ss", f"{a}", "-t", f"{b - a}", "-i", ep["video"], "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "17",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(name)], stdin=subprocess.PIPE)
    for k in range(int((b - a) * fps)):
        t = a + k / fps
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
        if not ok: break
        person = Image.fromarray(cv2.cvtColor(cv2.resize(f, (W, H)), cv2.COLOR_BGR2RGB)).convert("RGBA")
        cut = remove(person, session=sess, post_process_mask=True)           # الشخص بخلفية شفافة
        frame = (broll_frame(t) or bg0).copy()
        frame.alpha_composite(cut)                                           # الشخص فوق الـB-roll
        for c in cues: overlay.draw_cue(frame, c, t)                         # العناصر فوق الشخص (عند اليد)
        ff.stdin.write(frame.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("done", name.name)
