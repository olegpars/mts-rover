# Лёгкие копии для страницы отбора: proxy/<id>.mp4 (H.264, до 720p, faststart) и poster/<id>.jpg (кадр 0,1 с).
# id = первые 10 знаков sha1 от пути оригинала (тот же расчёт в build.py). Готовые файлы не пересчитываются.
# Запуск: python make_proxy.py  (после build.py, читает otbor.json)
import hashlib, json, os, subprocess
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
PX, PO = os.path.join(HERE, "proxy"), os.path.join(HERE, "poster")
os.makedirs(PX, exist_ok=True); os.makedirs(PO, exist_ok=True)


def pid(path):
    return hashlib.sha1(path.encode("utf-8")).hexdigest()[:10]


def one(src):
    i = pid(src)
    mp4, jpg = os.path.join(PX, i + ".mp4"), os.path.join(PO, i + ".jpg")
    err = ""
    if not os.path.exists(mp4):
        tmp = mp4 + ".tmp.mp4"
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-map", "0:v:0", "-map", "0:a:0?",
                            "-vf", "scale=-2:'min(720,ih)'", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", tmp],
                           capture_output=True, text=True)
        if r.returncode == 0: os.replace(tmp, mp4)
        else: err += r.stderr[-300:]
    if not os.path.exists(jpg):
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.1", "-i", src, "-frames:v", "1",
                            "-vf", "scale=640:-2", "-q:v", "4", jpg], capture_output=True, text=True)
        if r.returncode: err += r.stderr[-300:]
    return src, err


files = [i["file"] for b in json.load(open(os.path.join(HERE, "otbor.json"), encoding="utf-8"))["batches"] for i in b["items"]]
with ThreadPoolExecutor(6) as ex:
    bad = [(s, e) for s, e in ex.map(one, files) if e]
print("files", len(files), "errors", len(bad))
for s, e in bad: print(s, e)
