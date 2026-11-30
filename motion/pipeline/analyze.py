"""1) صوت -> كلمات بتوقيت  2) تتبع الأيدي والكتف لكل فريم -> analysis.json
python motion/pipeline/analyze.py motion/episodes/02/episode.json"""
import json, sys, pathlib, cv2
import mediapipe as mp
from faster_whisper import WhisperModel

ep = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[1]).parent
video = ep["video"]

model = WhisperModel("large-v3", compute_type="int8")
segs, _ = model.transcribe(video, language="ar", word_timestamps=True, vad_filter=True)
words = [{"t0": w.start, "t1": w.end, "w": w.word.strip()} for s in segs for w in s.words]

cap = cv2.VideoCapture(video); fps = cap.get(cv2.CAP_PROP_FPS)
pose = mp.solutions.pose.Pose(model_complexity=1)
frames, i = [], 0
while True:
    ok, f = cap.read()
    if not ok: break
    if i % 2 == 0:  # كل فريمين كفاية للتتبع
        r = pose.process(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)); L = r.pose_landmarks
        if L:
            g = lambda k: (L.landmark[k].x, L.landmark[k].y, L.landmark[k].visibility)
            P = mp.solutions.pose.PoseLandmark
            frames.append({"t": i / fps, "ls": g(P.LEFT_SHOULDER), "rs": g(P.RIGHT_SHOULDER),
                           "lw": g(P.LEFT_WRIST), "rw": g(P.RIGHT_WRIST), "nose": g(P.NOSE)})
    i += 1
json.dump({"fps": fps, "size": [int(cap.get(3)), int(cap.get(4))], "words": words, "frames": frames},
          open(out / "analysis.json", "w"), ensure_ascii=False)
print("words", len(words), "frames", len(frames))
