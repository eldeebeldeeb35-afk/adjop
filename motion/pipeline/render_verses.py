"""كل آية بتلاوتها -> فيديو شفاف (webm alpha) + نسخة mp4 على خلفية الهوية، المؤشر مع النطق.
حط التلاوات في motion/episodes/02/recitation/<id>.mp3 (id من items.json: mai nisa baqara tawba zumar)
python motion/pipeline/render_verses.py [id ...]"""
import json, sys, pathlib, subprocess
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import overlay, align

root = pathlib.Path(__file__).resolve().parents[1]
V = json.load(open(root / "quran/verses.json")); items = {a["id"]: a for a in json.load(open(root / "quran/items.json"))["ayat"]}
rec = root / "episodes/02/recitation"; out = root / "episodes/02/out"; out.mkdir(exist_ok=True)
(W, H), fps = overlay.S["size"], overlay.S["fps"]
ids = sys.argv[1:] or list(items)
model = None

def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]))

for i in ids:
    f = next((p for p in rec.glob(i + ".*")), None)
    if not f: print("مفيش تلاوة لـ", i); continue
    if model is None:
        from faster_whisper import WhisperModel; model = WhisperModel("large-v3", compute_type="int8")
    segs, _ = model.transcribe(str(f), language="ar", word_timestamps=True)
    src = [{"w": w.word, "t0": w.start, "t1": w.end} for s in segs for w in s.words]
    words = overlay.display_words(V[i]["verses"]); lead = 1.0
    d = dur(f)
    tim = align.align(words, [{"w": s["w"], "t0": s["t0"] + lead, "t1": s["t1"] + lead} for s in src], lead, lead + d)
    (out / f"verse_{i}.timing.json").write_text(json.dumps(tim))
    c = {"kind": "verse", "id": i, "words": words, "tim": tim, "label": items[i]["label"], "src": "", "y": H / 2}
    total = tim[-1][1] + 2.2
    for alpha in (True, False):
        name = out / (f"verse_{i}.webm" if alpha else f"verse_{i}.mp4")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
               "-itsoffset", f"{lead}", "-i", str(f), "-map", "0:v", "-map", "1:a", "-t", f"{total}"]
        cmd += (["-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "24", "-c:a", "libopus"] if alpha else
                ["-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac"]) + [str(name)]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for k in range(int(total * fps)):
            fr = Image.new("RGBA", (W, H), (0, 0, 0, 0) if alpha else overlay.hexc(overlay.S["ink"]))
            overlay.draw_verse(fr, c, k / fps); ff.stdin.write(fr.tobytes())
        ff.stdin.close(); ff.wait()
    print("done", i, round(total, 1), "s")
