# موشن الحلقات (ح2: معادلة الحلال والحرام)

خط إنتاج بالكود: الفيديو الخام → كلمات بتوقيت + تتبع الأيدي → تركيب (B-roll خلف الشخص، عناصر ذهبية قدّامه عند إيدك).

```bash
pip install -r motion/pipeline/requirements.txt
# حط الفيديو الخام في motion/episodes/02/raw.mp4 والـB-roll في motion/episodes/02/broll/
python motion/pipeline/analyze.py motion/episodes/02/episode.json   # تفريغ الصوت + تتبع الأيدي
python motion/pipeline/cues.py    motion/episodes/02/episode.json   # يطلّع cues.json (راجعه)
python motion/pipeline/render.py  motion/episodes/02/episode.json   # يرندر نوافذ الـcues فقط (--full للكل)
```

- الآيات (نص كامل + آية السياق) والأحاديث: `motion/quran/`. التلاوة تتحط في `episodes/02/recitation/<id>.mp3` ثم `python motion/pipeline/render_verses.py` يطلّع `out/verse_<id>.webm` (شفاف) و`.mp4` والمؤشر ماشي مع النطق. الأحاديث بتتركّب تلقائي في render.py مع كلامك.
- `episode.json`: الكلمات المحفّزة (حلال/حرام/٣ حاجات)، نص القائمة، ملفات الـB-roll وتوقيتها.
- «حلال/حرام» تظهر عند اليد المرفوعة (معصم أعلى من الكتف)، ولو اليد مش ظاهرة تظهر على `side`.
- «٣ حاجات» تظهر نقطة نقطة كل `gap` ثانية.
- `style.json`: ألوان وخطوط الهوية. ستايل ح1 لسه محتاج وصفك عشان يتظبط في `overlay.py`.
- الخرج في `motion/episodes/02/out/` مقاطع mp4 1080p (25fps) بصوت الأصل؛ ركّبها في المونتاج مكان نفس الوقت.
- لم تُجرَّب على فيديو حقيقي بعد؛ رسم العناصر اتجرّب بس.
