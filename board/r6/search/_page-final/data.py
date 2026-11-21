# Финальный отбор МТС (21.11): всё, что Олег сохранял по городу, въезду и квартире (р9 страница, р10 отбор по листам, р11 страница) + р12.
import json
from pathlib import Path
from PIL import Image
F = Path(__file__).resolve().parent.parent
O = F / "_page-final" / "img"
DIRS = {"cx": "codex", "nb": "nanobanana", "sd": "seedream", "k3": "k3", "gk": "grok", "co": "codex", "na": "nanobanana", "se": "seedream"}
NAME = {"codex": "GPT Image", "nanobanana": "Nano Banana Pro", "seedream": "Seedream 5 Pro", "k3": "Krea 3", "grok": "Grok"}
def ver(path):
    v = {}
    p = F / path
    if p.exists():
        for l in p.read_text(encoding="utf-8").splitlines():
            q = l.split("\t")
            if len(q) >= 2: v[q[0]] = [q[1], q[2] if len(q) > 2 else ""]
    return v
V10, V11, V12 = ver("_acceptance/r10/verdicts.tsv"), ver("_acceptance/r11/verdicts.tsv"), ver("_acceptance/r12/verdicts.tsv")
V13 = ver("_acceptance/r13/verdicts.tsv")
def it(model, id_, n, cap, v=None, note=""):
    src = F / model / f"{id_}.png"
    if not src.exists(): return None
    dst = O / f"{id_}.jpg"
    if not dst.exists():
        im = Image.open(src).convert("RGB"); im.thumbnail((1600, 1600)); im.save(dst, quality=80, optimize=True)
    return {"id": id_, "n": n, "m": NAME[model], "cap": cap, "v": v or ["", ""], "note": note}
cap10 = {l.split("\t")[0]: l.split("\t")[1] for l in (F / "captions-r10.tsv").read_text(encoding="utf-8").splitlines() if l}
cap11 = {l.split("\t")[0]: l.split("\t")[1] for l in (F / "captions-r11.tsv").read_text(encoding="utf-8").splitlines() if l}
def r10(n, id_, note=""):
    return it(DIRS[id_.split("-")[2]], id_, n, cap10.get(id_, ""), None, note)
def r11(n, id_, note=""):
    return it(DIRS[id_.split("-")[-1]] if id_.startswith("r11-ed-") else DIRS[id_.split("-")[2]], id_, n, cap11[id_].split(": ", 1)[-1], V11.get(id_), note)
CAP12 = {}
p12 = F / "captions-r12.tsv"
if p12.exists():
    for l in p12.read_text(encoding="utf-8").splitlines():
        q = l.split("\t"); CAP12[q[0]] = (q[1], q[2])
L12 = {"r12-e5-x2-nb": "E5 · 2× · NB", "r12-e5-x2-cx": "E5 · 2× · GPT", "r12-e5-x15-nb": "E5 · 1,5× · NB", "r12-e5-x15-cx": "E5 · 1,5× · GPT",
       "r12-e5-door-nb": "E5 · дверца · NB", "r12-e5-door-cx": "E5 · дверца · GPT", "r12-v2-nb": "V2.1", "r12-v2-cx": "V2.2",
       "r12-v8-nb": "V8.1", "r12-v8-cx": "V8.2", "r12-v11-nb": "V11.1", "r12-v11-cx": "V11.2",
       "r12-v5-co-01": "V5.1", "r12-v5-co-02": "V5.2", "r12-v5-co-03": "V5.3", "r12-v5-na-04": "V5.4", "r12-v5-na-05": "V5.5", "r12-v5-se-06": "V5.6"}
r12 = [it(CAP12[i][1], i, L12[i], CAP12[i][0].rsplit(" (", 1)[0].split(": ", 1)[-1], V12.get(i)) for i in L12 if i in CAP12]
LBL13 = {"edge": "кромка", "pulse": "след", "smart": "покрытие", "free": "свободно"}
CAP13 = {l.split("	")[0]: l.split("	")[1] for l in (F / "captions-r13.tsv").read_text(encoding="utf-8").splitlines() if l} if (F / "captions-r13.tsv").exists() else {}
r13 = [it("codex", i, i.split("-")[1].upper() + ".2 · " + LBL13[i.split("-")[2]], CAP13[i].rsplit(" (", 1)[0].split(": ", 1)[-1], V13.get(i)) for i in CAP13]
r13 = [x for x in r13 if x]
r9cap = "р9, до созвона 20.11"
S = [
 {"key": "city", "title": "Город", "short": "Город", "why": "Сохранённое по городу за все раунды. После созвона 20.11 клиент просил меньше глянца и реализм света.", "groups": [
   {"t": "р13 · футуристичная дорожка роверов: кромка, след впереди ровера, умное покрытие, на выбор модели", "items": [x for x in r13 if x["v"][0] != "FAIL"]},
   {"t": "р11 · основа, ты положил (C4.2 - основной)", "items": [r11("C4.2", "r11-ed-c4-cx", "ты: «это - основной»"), r11("C5.2", "r11-ed-c5-cx"), r11("C9.2", "r11-ed-c9-cx")]},
   {"t": "р10 · твой отбор по листам", "items": [r10("C4", "r10-city-cx-04"), r10("C5", "r10-city-nb-01"), r10("C9", "r10-city-sd-01"),
       r10("C10", "r10-city-sd-02", "ты: «пока ничего не надо делать, потом, если что, заменим машину»"), r10("C18", "r10-city-gk-02", "ты: заменить ровер на наш и убрать задних; правку C18 в р11 не сохранял")]},
   {"t": "р9 · сохранено на странице р9 (до созвона 20.11)", "items": [it("codex", "r9-city-19", "р9 city-19", r9cap, None, "было «В работу»"),
       it("codex", "r9-city-12", "р9 city-12", r9cap), it("codex", "r9-city-18", "р9 city-18", r9cap), it("k3", "r9-city-01", "р9 city-01", r9cap),
       it("k3", "r9-city-02", "р9 city-02", r9cap), it("nanobanana", "r9-city-08", "р9 city-08", r9cap), it("nanobanana", "r9-city-10", "р9 city-10", r9cap),
       it("seedream", "r9-city-03", "р9 city-03", r9cap), it("seedream", "r9-city-05", "р9 city-05", r9cap), it("seedream", "r9-city-07", "р9 city-07", r9cap)]},
   {"t": "р13 · брак (для полноты)", "items": [x for x in r13 if x["v"][0] == "FAIL"]},
 ]},
 {"key": "entry", "title": "Въезд ровера", "short": "Въезд", "why": "Новое р12 по твоим комментариям, ниже то, от чего отталкивались.", "groups": [
   {"t": "р12 · новое по твоим комментариям", "items": [x for x in r12 if x and x["v"][0] != "FAIL"]},
   {"t": "р11 · ты сохранил или прокомментировал", "items": [r11("E1.2", "r11-ed-e1-cx"), r11("V2", "r11-entry-co-02", "основа V2.1-V2.2"),
       r11("V5", "r11-entry-co-05", "основа V5.1-V5.6"), r11("V8", "r11-entry-na-08", "основа V8.1-V8.2"), r11("V11", "r11-entry-se-11", "основа V11.1-V11.2")]},
   {"t": "р10 · твой отбор по листам", "items": [r10("E5", "r10-entry-nb-01", "оригинал для правок E5 в р12"), r10("E1", "r10-entry-cx-01")]},
   {"t": "р12 · брак (для полноты): Nano Banana не уменьшил ровер, Seedream - лопасти сведены за ровером", "items": [x for x in r12 if x and x["v"][0] == "FAIL"]},
 ]},
 {"key": "home", "title": "Квартира с девочкой", "short": "Квартира", "why": "Сохранённое в р11 и три кадра р10, от которых отталкивались.", "groups": [
   {"t": "р11 · ты сохранил", "items": [r11("K2", "r11-h12-na-02"), r11("K4", "r11-h12-co-04"), r11("K7", "r11-home-co-03"), r11("K12", "r11-home-se-08")]},
   {"t": "р10 · исходные H1, H4, H12", "items": [r10("H1", "r10-home-cx-01"), r10("H4", "r10-home-cx-04", "люк был в глухой стене, K7 - то же в матовом стекле"), r10("H12", "r10-home-sd-04")]},
 ]},
]
for s in S:
    s["groups"] = [g for g in s["groups"] if [x for x in g["items"] if x]]
    for g in s["groups"]: g["items"] = [x for x in g["items"] if x]
t = (F / "_page-final/template.html").read_text(encoding="utf-8")
(F / "_page-final/index.html").write_text(t.replace("__DATA__", json.dumps({"sections": S}, ensure_ascii=False)), encoding="utf-8")
print({s["key"]: sum(len(g["items"]) for g in s["groups"]) for s in S}, "img", len(list(O.iterdir())))
