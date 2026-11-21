# Листы р11 для Олега: правки (исходник р10 | Nano Banana | GPT Image), квартира (K1..), въезды (V1..).
# Вердикты - _acceptance/r11/verdicts.tsv (id<TAB>PASS|FAIL|спорно<TAB>коротко). Запуск: py -3.11 make_sheets_r11.py
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

F = Path(__file__).parent
OUT = F / "_sheets" / "r11"
OUT.mkdir(parents=True, exist_ok=True)
DIR = {"nanobanana": "nanobanana", "codex": "codex", "seedream": "seedream"}
NAME = {"nanobanana": "Nano Banana Pro", "codex": "GPT Image", "seedream": "Seedream 5 Pro"}
rows = [l.split("\t") for l in (F / "captions-r11.tsv").read_text(encoding="utf-8").splitlines() if l]
cap = {r[0]: (r[1], r[2]) for r in rows}
r10 = {}
for l in (F / "_sheets/r10/index.tsv").read_text(encoding="utf-8").splitlines():
    n, i = l.split("\t"); r10[n] = i
ver = {}
vf = F / "_acceptance/r11/verdicts.tsv"
if vf.exists():
    for l in vf.read_text(encoding="utf-8").splitlines():
        p = l.split("\t")
        if len(p) >= 2:
            ver[p[0]] = (p[1], p[2] if len(p) > 2 else "")
font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 22)
fontb = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 24)
TW, TH, PAD, TXT = 640, 360, 14, 96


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


def r10_path(n):
    id_ = r10[n]
    m = id_.split("-")[2]
    d = {"cx": "codex", "nb": "nanobanana", "sd": "seedream", "k3": "k3", "gk": "grok"}[m]
    return F / d / f"{id_}.png"


def tile(sheet, d, x, y, path, label, text, id_=None):
    if path and path.exists():
        im = Image.open(path).convert("RGB"); im.thumbnail((TW, TH))
        sheet.paste(im, (x + (TW - im.width) // 2, y + (TH - im.height) // 2))
    else:
        d.rectangle([x, y, x + TW, y + TH], outline=(180, 180, 180)); d.text((x + 20, y + 20), "нет кадра", font=font, fill=(150, 150, 150))
    d.text((x, y + TH + 4), label, font=fontb, fill="black")
    v, why = ver.get(id_, ("", "")) if id_ else ("", "")
    if v:
        col = {"PASS": (0, 130, 0), "FAIL": (200, 0, 0)}.get(v, (180, 110, 0))
        d.text((x + TW - d.textlength(v, font=fontb), y + TH + 4), v, font=fontb, fill=col)
    lines = wrap(d, text, TW, font)[:2]
    if v == "FAIL" and why:
        lines = lines[:1] + wrap(d, "брак: " + why, TW, font)[:1]
    elif v == "спорно" and why:
        lines = lines[:1] + wrap(d, "спорно: " + why, TW, font)[:1]
    for j, ln in enumerate(lines):
        c = (200, 0, 0) if ln.startswith("брак") else (180, 110, 0) if ln.startswith("спорно") else (60, 60, 60)
        d.text((x, y + TH + 34 + j * 26), ln, font=font, fill=c)


def grid(name, title, cells, cols):
    nrows = (len(cells) + cols - 1) // cols
    W = cols * (TW + PAD) + PAD
    H = 70 + nrows * (TH + TXT + PAD) + PAD
    sheet = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(sheet)
    d.text((PAD, 18), title, font=fontb, fill="black")
    for k, c in enumerate(cells):
        if c is None:
            continue
        tile(sheet, d, PAD + (k % cols) * (TW + PAD), 70 + (k // cols) * (TH + TXT + PAD), *c)
    sheet.save(OUT / f"MTS-r11-{name}.jpg", quality=88)
    print(name, sum(1 for c in cells if c))


idx = open(OUT / "index.tsv", "w", encoding="utf-8")
# 1. Правки: строка = исходник р10 | NB | GPT
cells = []
for n in ["C4", "C5", "C9", "C18", "E5", "E1"]:
    cells.append((r10_path(n), f"{n} · было (р10)", "исходник", None))
    for suf, k in [("nb", 1), ("cx", 2)]:
        id_ = f"r11-ed-{n.lower()}-{suf}"
        m = cap[id_][1]
        cells.append((F / DIR[m] / f"{id_}.png", f"{n}.{k} · {NAME[m]}", cap[id_][0].split(": ", 1)[1], id_))
        idx.write(f"{n}.{k}\t{id_}\n")
grid("edits", "МТС р11 · Правки по отбору · слева было, справа два варианта · 20.11", cells, 3)

# 2. Квартира: исходники H1, H4, H12, затем K1..
for scene, pref, src, ids, ttl in [
    ("home", "K", ["H1", "H4", "H12"], [r[0] for r in rows if r[0].startswith(("r11-h12-", "r11-home-"))], "Квартира с девочкой"),
    ("entry", "V", ["E5"], [r[0] for r in rows if r[0].startswith("r11-entry-")], "Въезды ровера"),
]:
    cells = [(r10_path(n), f"{n} · было (р10)", "исходник для сравнения", None) for n in src]
    cells += [None] * ((4 - len(cells) % 4) % 4)
    for k, id_ in enumerate(ids, 1):
        m = cap[id_][1]
        cells.append((F / DIR[m] / f"{id_}.png", f"{pref}{k} · {NAME[m]}", cap[id_][0], id_))
        idx.write(f"{pref}{k}\t{id_}\n")
    grid(scene, f"МТС р11 · {ttl} · {len(ids)} вариантов · 20.11", cells, 4)
idx.close()
