# Листы р10 для Олега: по сцене (city, entry, home) - сетка 4 колонки, под кадром номер, модель, подпись и вердикт приёмки.
# Вердикты - _acceptance/r10/verdicts.tsv (id<TAB>PASS|FAIL|спорно<TAB>коротко). Запуск: py -3.11 make_sheets_r10.py
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

F = Path(__file__).parent
OUT = F / "_sheets" / "r10"
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "index.tsv").unlink(missing_ok=True)
MODEL = {"cx": ("codex", "GPT Image"), "nb": ("nanobanana", "Nano Banana Pro"), "sd": ("seedream", "Seedream 5 Pro"),
         "k3": ("k3", "Krea 3"), "gk": ("grok", "Grok")}
ORDER = ["cx", "nb", "sd", "k3", "gk"]
cap = {l.split("\t")[0]: l.split("\t")[1] for l in (F / "captions-r10.tsv").read_text(encoding="utf-8").splitlines() if l}
ver = {}
vf = F / "_acceptance/r10/verdicts.tsv"
if vf.exists():
    for l in vf.read_text(encoding="utf-8").splitlines():
        p = l.split("\t")
        if len(p) >= 2:
            ver[p[0]] = (p[1], p[2] if len(p) > 2 else "")
font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 22)
fontb = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 24)
TW, TH, PAD, TXT = 640, 360, 14, 96
TITLE = {"city": "Город", "entry": "Въезд ровера", "home": "Квартира"}


def wrap(d, text, w, f):
    out, line = [], ""
    for word in text.split():
        t = (line + " " + word).strip()
        if d.textlength(t, font=f) > w:
            out.append(line); line = word
        else:
            line = t
    out.append(line)
    return out


for scene in ["city", "entry", "home"]:
    items = []
    for m in ORDER:
        for i in range(1, 5):
            id_ = f"r10-{scene}-{m}-{i:02d}"
            p = F / MODEL[m][0] / f"{id_}.png"
            if p.exists():
                items.append((id_, m, p))
    cols = 4
    rows = (len(items) + cols - 1) // cols
    W = cols * (TW + PAD) + PAD
    H = 70 + rows * (TH + TXT + PAD) + PAD
    sheet = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(sheet)
    d.text((PAD, 18), f"МТС р10 · {TITLE[scene]} · {len(items)} вариантов · 20.11", font=fontb, fill="black")
    for k, (id_, m, p) in enumerate(items):
        x = PAD + (k % cols) * (TW + PAD)
        y = 70 + (k // cols) * (TH + TXT + PAD)
        im = Image.open(p).convert("RGB")
        im.thumbnail((TW, TH))
        sheet.paste(im, (x + (TW - im.width) // 2, y + (TH - im.height) // 2))
        n = f"{scene[0].upper()}{k + 1}"
        v, why = ver.get(id_, ("", ""))
        col = {"PASS": (0, 130, 0), "FAIL": (200, 0, 0)}.get(v, (180, 110, 0))
        d.text((x, y + TH + 4), f"{n} · {MODEL[m][1]}", font=fontb, fill="black")
        if v:
            d.text((x + TW - d.textlength(v, font=fontb), y + TH + 4), v, font=fontb, fill=col)
        lines = wrap(d, cap.get(id_, ""), TW, font)[:2]
        if v == "FAIL" and why:
            lines = lines[:1] + wrap(d, "брак: " + why, TW, font)[:1]
        for j, ln in enumerate(lines):
            d.text((x, y + TH + 34 + j * 26), ln, font=font, fill=(200, 0, 0) if ln.startswith("брак") else (60, 60, 60))
        (OUT / "index.tsv").open("a", encoding="utf-8").write(f"{n}\t{id_}\n")
    sheet.save(OUT / f"MTS-r10-{scene}.jpg", quality=88)
    print(scene, len(items))
