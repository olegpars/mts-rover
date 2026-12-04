# Собирает otbor.json: все варианты шота «город, ровер едет» + въезд (ровер по дорожке к дому).
# Разрешение и дата - из ffprobe и времени файла; подписи - по журналам state.md прогонов r38-r77.
# Запуск: python build.py
import json, os, subprocess, datetime, hashlib

B = "D:/AI_main/Artifacts/mts-rover/site/board/"
R72 = B + "r72-pravki-mts-2026-11-30/"
R76 = B + "r76-sverka-os-2026-12-02/"
R77 = B + "r77-stills-2026-12-02/"
K = B + "svodka-kuski-2026-11-27/kuski/"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "otbor.json")


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                        "-show_entries", "stream=width,height", "-of", "csv=p=0", p],
                       capture_output=True, text=True)
    wh = r.stdout.strip().split("\n")[0].replace(",", "×")
    d = datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime("%d.%m")
    return wh, d


missing = []


def it(path, run, how, size, rem="", prev=None, date=None):
    if not os.path.exists(path):
        missing.append(path)
        return {"file": path, "note": "НЕТ ФАЙЛА"}
    wh, d = probe(path)
    d = date or d
    note = f"{run} · {how} · ровер {size} · {wh} · {d}"
    if rem:
        note += f" · {rem}"
    o = {"file": path, "note": note}
    # лёгкие копии из make_proxy.py: картинка в сетке и H.264 до 720p для просмотра (Comet висел на 133 оригиналах)
    i = hashlib.sha1(path.encode("utf-8")).hexdigest()[:10]
    if os.path.exists(os.path.join(HERE, "poster", i + ".jpg")):
        o["poster"] = "poster/" + i + ".jpg"
    if os.path.exists(os.path.join(HERE, "proxy", i + ".mp4")):
        o["play"] = "proxy/" + i + ".mp4"
    if prev:
        o["prev"] = prev
    return o


batches = []

# ---------- Город, обычный ровер ----------
o73 = R72 + "out/"
batches.append({"title": "Город 01.12 (r73-r74): правки ровера, обычный размер",
  "note": "Шот города 4 с, ровер заменяли в кропе за ним и вклеивали обратно. Swap6 вернули в сборку 02.12 после того, как клиент снял уменьшенный r75",
  "items": [
    it(o73 + "r73-gorod-sd-swap-1080.mp4", "r73", "Krea Video Swap (Seedance 2.5) по кропу за ровером, вклейка эллипсом", "норм",
       "Олег: «самый нормальный, но кусты дёргаются»"),
    it(o73 + "r73-gorod-sd-swap2-1080.mp4", "r73", "тот же Swap, вклейка по силуэту (paste_matte)", "норм",
       "кусты не дёргаются; Олег: «ровер всё равно дрожит»", prev=o73 + "r73-gorod-sd-swap-1080.mp4"),
    it(R72 + "r73/gorod-sd-swap3.mp4", "r73", "тот же Swap, промежуточный прогон против дрожи, без звука", "норм",
       "", prev=o73 + "r73-gorod-sd-swap2-1080.mp4"),
    it(R72 + "r73/gorod-sd-swap4.mp4", "r73", "тот же Swap, промежуточный прогон против дрожи, без звука", "норм",
       "", prev=R72 + "r73/gorod-sd-swap3.mp4"),
    it(R72 + "r73/gorod-sd-swap5.mp4", "r73", "тот же Swap, промежуточный прогон против дрожи, без звука", "норм",
       "", prev=R72 + "r73/gorod-sd-swap4.mp4"),
    it(o73 + "r73-gorod-sd-swap6-1080.mp4", "r73", "тот же Swap, точная вклейка, маска по 31 кадру (paste_tavg)", "норм",
       "Swap6: в утверждённой сборке 02.12 (r76)", prev=R72 + "r73/gorod-sd-swap5.mp4"),
    it(o73 + "r73-gorod-kling-1080.mp4", "r73", "Kling 4.0 Omni Edit по листу, ровер уменьшен своей вклейкой x0,41", "норм",
       "Олег: «квадрат вокруг, не прокатит»"),
    it(o73 + "r73-gorod-sd-edit-1080.mp4", "r73", "Krea Edit Video (Seedance 2.5, только промт)", "норм, выше прежнего",
       "в журнале брак: «улыбка» осталась, значок и надпись на переде"),
    it(o73 + "r74-gorod-v1-1080.mp4", "r74", "Krea Generate Video: первый кадр Nano Banana + видео-образец, вклейка", "крупнее Swap на 20-30%",
       "Олег: «на крыше дырки, колёса не норм»"),
    it(o73 + "r74-gorod-v1b-1080.mp4", "r74", "та же генерация v1, новая маска (крыша и колёса целые)", "крупнее Swap на 20-30%",
       "", prev=o73 + "r74-gorod-v1-1080.mp4"),
  ]})

batches.append({"title": "Город 30.11 (r72): новые генерации, апскейл, первые правки в Krea",
  "note": "Город с людьми слева. gorod-fix (v2) шёл в сборке показа клиенту 01.12; его ровер Swap - основа правок r73",
  "items": [
    it(o73 + "r72-gorod.mp4", "r72", "Dreamina Seedance 2.5, правка по видео-рефу D2", "крупный, не уменьшен",
       "в журнале брак: семья на проезжей части"),
    it(o73 + "r72-gorod-2.mp4", "r72", "Dreamina Seedance 2.5, правка по видео-рефу, повтор", "крупный, не уменьшен",
       "люди слева годны, машина почернела"),
    it(o73 + "r72-gorod-S.mp4", "r72", "Dreamina Seedance 2.5 от стилла GPT Image CITY-codex-2 + ровер", "норм (~½ от D2)",
       "в журнале годен; в сборке 30.11"),
    it(o73 + "r72-gorod-S-720.mp4", "r72", "Dreamina 720p по видео-рефу gorod-S", "норм",
       "Олег: «очень блюрный»", prev=o73 + "r72-gorod-S.mp4"),
    it(o73 + "r72-regen-gorodS-720.mp4", "r72", "Dreamina 720p, перегенерация по видео-рефу gorod-S", "норм",
       "пары идут правильно, машина едет", prev=o73 + "r72-gorod-S.mp4"),
    it(o73 + "r72-gorod-HQ-1080.mp4", "r72", "Dreamina 1080p от стилла Seedream HQ", "норм",
       "Олег: пары идут не в ту сторону, машина плывёт"),
    it(o73 + "r72-gorod-astra2-1080.mp4", "r72", "Topaz Astra 2 в Krea (апскейл regen-gorodS-720)", "норм",
       "", prev=o73 + "r72-regen-gorodS-720.mp4"),
    it(R72 + "edit/gorod-rover-comp.mp4", "r72", "Astra + Krea Video Swap ровера по неподвижному кропу, вклейка", "норм",
       "первый Swap ровера", prev=o73 + "r72-gorod-astra2-1080.mp4"),
    it(o73 + "r72-gorod-fix-astra2-1080.mp4", "r72", "то же + пара слева убрана Krea Edit Video ×2", "норм",
       "v2, показ клиенту 01.12; «грустная улыбка» у ровера", prev=R72 + "edit/gorod-rover-comp.mp4"),
  ]})

batches.append({"title": "Город: сырые генерации по кропу за ровером (до вклейки в кадр)",
  "note": "Квадратный кроп вокруг ровера, как его вернула модель. Отсюда ровер вырезали и клеили в город",
  "items": [
    it(R72 + "edit/res-1.mp4", "r72", "Krea Video Swap, неподвижный кроп 400", "норм", "основа gorod-rover-comp"),
    it(R72 + "edit/res-rover-vyrezka.mp4", "r72", "Krea Video Swap, второй проход, реф - вырезка", "норм",
       "ровер почти не изменился; ошибка рефа и промта"),
    it(R72 + "edit/res-rover-list.mp4", "r72", "Krea Video Swap, второй проход, реф - лист", "норм",
       "ровер почти не изменился"),
    it(R72 + "r73/res-sd-swap.mp4", "r73", "Krea Video Swap по кропу, едущему за ровером", "норм", "основа Swap-Swap6"),
    it(R72 + "r73/res-sd-edit.mp4", "r73", "Krea Edit Video по кропу за ровером", "норм, выше", "89 кадров"),
    it(R72 + "r73/res-kling.mp4", "r73", "Kling 4.0 Omni Edit по листу", "в 2,4 раза крупнее", "ровер точно по листу"),
    it(R72 + "r74/vid/v1.mp4", "r74", "Krea Generate Video: первый кадр nb2a + видео-образец", "крупнее Swap на 20-30%",
       "ровер «фургоном»"),
    it(R72 + "r75/vid/g1.mp4", "r75", "Krea Seedance 2.5: End frame + реф + видео-образец", "норм",
       "в журнале брак: кадры 0-92 старый ровер, на 93 скачок"),
  ]})

R70 = B + "r70-devochka-gorod-2026-11-29/out/"
batches.append({"title": "Город 29.11 (r70, r67): камера сверху, OpenArt, Dreamina, Runway",
  "note": "D2 был городом в финале 29.11 и основой правок 30.11",
  "items": [
    it(R70 + "B1-gorod-sneg-kran.mp4", "r70", "OpenArt Seedance 2.5, кран вперёд + пан влево, снег", "норм, к концу крупнеет",
       "ровер едет визором от камеры (задом)"),
    it(R70 + "B2-gorod-sneg-bokovoy.mp4", "r70", "OpenArt Seedance 2.5, боковой пролёт, снег", "норм",
       "в журнале брак: ровер съезжает на дорогу"),
    it(R70 + "C1-gorod-za-roverom.mp4", "r70", "OpenArt Seedance 2.5, камера за ровером", "норм",
       "брак: едет задом"),
    it(R70 + "C2-gorod-kran-vverh.mp4", "r70", "OpenArt Seedance 2.5, кран вверх", "норм", "брак: едет задом"),
    it(R70 + "D1-gorod-k-kamere-otezd.mp4", "r70", "OpenArt Seedance 2.5, ровер к камере, отъезд", "норм", "брак: едет задом"),
    it(R70 + "D2-gorod-k-kamere-kran.mp4", "r70", "OpenArt Seedance 2.5, ровер к камере, кран", "крупный (~1,45 эталона)",
       "годен, в финале 29.11"),
    it(R70 + "E1-dreamina-sd25-720p.mp4", "r70", "Dreamina Seedance 2.5 720p по промту D2", "норм",
       "Олег: брак, машина стоит"),
    it(R70 + "E2-dreamina-sd20-720p.mp4", "r70", "Dreamina Seedance 2.0 720p по промту D2", "норм",
       "Олег: брак, машина едет задом"),
    it(B + "r67-runway-2026-11-29/out/V1-A10-elka.mp4", "r67", "Seedance 2.5 в Runway, ролик 10 с целиком", "норм",
       "город в начале; Олег: камера снизу"),
  ]})

batches.append({"title": "Город 27.11: кусок «город» из целых роликов (r40-r53, Kling, MAGI-2)",
  "note": "Вырезано из целых генераций 27.11 по границам сцен (сводка svodka-kuski). r47 - в Topaz 1080p",
  "items": [
    it(B + "r71-chernovaya-sborka-2026-11-29/parts/2-gorod-zaglushka.mp4", "r47", "Seedance, r45 + въезд без пересечения дороги; Topaz 1080p", "норм",
       "вариант 3, клиенту 28.11", date="27.11"),
    it(K + "3-gorod-r47hd.mp4", "r47", "повтор r47 в Seedance 2.5 1080p (новый бросок)", "норм"),
    it(K + "3-gorod-r47-2.mp4", "r47-2", "повтор r47, бросок 2", "норм"),
    it(K + "3-gorod-r47-3.mp4", "r47-3", "повтор r47, бросок 3", "норм"),
    it(K + "3-gorod-r47-4.mp4", "r47-4", "повтор r47, бросок 4", "норм"),
    it(K + "3-gorod-kling.mp4", "r47", "промт и рефы r47 в Kling 4.0", "норм"),
    it(K + "3-gorod-magi2.mp4", "r47", "промт и рефы r47 в Higgsfield MAGI-2", "норм"),
    it(K + "3-gorod-r48.mp4", "r48", "r47 + рефы города и квартиры Nano Banana «кино»", "норм"),
    it(K + "3-gorod-r49.mp4", "r49", "r47 + согласованный въезд", "норм"),
    it(K + "3-gorod-r50.mp4", "r50", "r47 + дверь ниши в два этапа", "норм"),
    it(K + "3-gorod-r52.mp4", "r52", "согласованные шоты в свете «кино»", "норм"),
    it(K + "3-gorod-r53.mp4", "r53", "как r47 + дверь в два этапа, 11 с", "норм"),
    it(K + "3-gorod-r45.mp4", "r45", "текст r43 + рефы ровера и города", "норм"),
    it(K + "3-gorod-r44a.mp4", "r44-A", "камера A: сквозное движение", "норм"),
    it(K + "3-gorod-r44b.mp4", "r44-B", "камера B: склейки-рифмы", "норм"),
    it(K + "3-gorod-r43city.mp4", "r43", "один реф - город", "норм"),
    it(K + "3-gorod-r43hub.mp4", "r43", "один реф - хаб", "норм"),
    it(K + "3-gorod-r43rover.mp4", "r43", "один реф - ровер", "норм"),
    it(K + "3-gorod-r43k.mp4", "r43", "Kling, рефы r43", "норм"),
    it(K + "3-gorod-r42.mp4", "r42", "Seedance 2.5, текстовый промт", "норм"),
    it(K + "3-gorod-r42d.mp4", "r42", "драфт, текстовый промт", "норм"),
    it(K + "3-gorod-r40s.mp4", "r40", "три шота по кадрам-ключам, Seedance 480p", "норм"),
    it(K + "3-gorod-r40k.mp4", "r40", "три шота по кадрам-ключам, Kling 720p", "норм"),
  ]})

S38 = B + "r38-rolik-2026-11-25/out/sceny/"
batches.append({"title": "Город 25.11 (r38): сцена 3 из восьми роликов",
  "note": "Ролики A-D, D2, V1 (copilot v1), Dreamina Seedance 480p; вырезана сцена «Город»",
  "items": [it(S38 + f"{v}-3.mp4", "r38", f"ролик {v}, Dreamina Seedance 480p", "норм") for v in
            ["A", "B", "C", "D", "D2-1", "D2-2", "V1-1", "V1-2"]]})

# ---------- Въезд: ровер по дорожке к дому ----------
V77 = R77 + "video/"
batches.append({"title": "Въезд 02.12 (r77): новый шот от стилла nb-3, ровер по листу",
  "note": "Ровер едет по дорожке к тоннелю в доме. Сборка A с omni-people 1080p утверждена Олегом 02.12",
  "items": [
    it(V77 + "vezd-nb3-omni-people-1080p.mp4", "r77", "Dreamina Seedance 2.5, Omni-реф стилл nb-3, люди прописаны", "норм",
       "в утверждённой сборке A 02.12"),
    it(V77 + "vezd-nb3-omni-draft-480p.mp4", "r77", "Dreamina Seedance 2.5 Draft, Omni-реф nb-3 (последний кадр)", "норм"),
    it(V77 + "vezd-nb3-podyezd-draft-480p.mp4", "r77", "Dreamina Seedance 2.5 Draft, первый и последний кадр", "норм",
       "подъезжает и встаёт, в тоннель не въезжает"),
    it(V77 + "vezd-nb3-draft-480p.mp4", "r77", "Dreamina Seedance 2.5 Draft, первый кадр nb-3", "норм"),
    it(R76 + "vezd/nb3/vezd-B-old6-18-nb3-38-68.mp4", "r76", "монтаж: k170 кадры 6-18 + nb3 38-68", "норм",
       "вариант B; люди перескакивают на стыке"),
  ]})

VP = R76 + "vezd/precise/"
batches.append({"title": "Въезд 02.12 (r76): ровер увеличен x1,35 и x1,7",
  "note": "Кадры начала и конца - GPT Image, видео - Krea Seedance 2.5 Start+End. Гибрид k170 утверждён утром 02.12",
  "items": [
    it(R76 + "vezd/gen/vezd-k135-1080.mp4", "r76", "Krea Seedance 2.5 Start+End, lanczos до 1080", "x1,35 к прежнему"),
    it(R76 + "vezd/gen/vezd-k170-1080.mp4", "r76", "Krea Seedance 2.5 Start+End, lanczos до 1080", "x1,7 к прежнему",
       "отправлялся клиенту («кажется норм»)"),
    it(VP + "vezd-k170-precise25-1080-raw.mp4", "r76", "Starlight Precise 2.5 в Krea, окно 2,2 с", "x1,7",
       "", prev=R76 + "vezd/gen/vezd-k170-1080.mp4"),
    it(VP + "vezd-k170-astra2-mid-1080-raw.mp4", "r76", "Topaz Astra 2 Middle в Krea, окно 2,2 с", "x1,7",
       "в журнале: ровер снова «машина» - номер, огни", prev=R76 + "vezd/gen/vezd-k170-1080.mp4"),
    it(VP + "vezd-k170-gibrid-precise-lyudi-astra-1080.mp4", "r76", "гибрид: Precise везде, люди из Astra", "x1,7",
       "утверждён Олегом 02.12 утром", prev=VP + "vezd-k170-precise25-1080-raw.mp4"),
    it(VP + "vezd-k170-gibrid-stena-1080.mp4", "r76", "гибрид + чистая стена вклейкой", "x1,7",
       "", prev=VP + "vezd-k170-gibrid-precise-lyudi-astra-1080.mp4"),
    it(R76 + "stena/edit/dl/stena-edit-1080-raw.mp4", "r76", "Dreamina Seedance 2.0, правка «стена чистая» по видео гибрида", "x1,7",
       "люди и ровер мягче", prev=VP + "vezd-k170-gibrid-precise-lyudi-astra-1080.mp4"),
    it(VP + "vezd-k170-gibrid-stena-edit-1080.mp4", "r76", "гибрид + стена из правки Dreamina по маске", "x1,7",
       "", prev=R76 + "stena/edit/dl/stena-edit-1080-raw.mp4"),
  ]})

batches.append({"title": "Въезд 29-30.11 (r67, r72): ровер прежнего размера",
  "note": "До уменьшения ровера во въезде",
  "items": [
    it(B + "r67-runway-2026-11-29/out/V3-proezd.mp4", "r67", "Seedance 2.5 в Runway, ролик 10 с целиком", "норм",
       "город снизу, въезд 2-4 с ушёл в финал 29.11"),
    it(o73 + "r72-vezd.mp4", "r72", "Dreamina Seedance 2.5, правка по видео-рефу V3", "крупный",
       "люди у дома годны, ровер не уменьшен"),
    it(o73 + "r72-vezd-S.mp4", "r72", "Dreamina Seedance 2.5 от стилла GPT Image VEZD-codex-1", "~60% прежнего",
       "в журнале годен; въезжает в арку к 2,8 с"),
  ]})

batches.append({"title": "Въезд 27.11: кусок «въезд» из целых роликов (r40-r53, Kling, MAGI-2)",
  "note": "Те же ролики, что в пачке «Город 27.11». Отбраковка въезда 27.11: r50, MAGI-2, Kling, r47-2 (подъёмник больше шахты)",
  "items": [
    it(K + "4-vezd-r47hd.mp4", "r47", "повтор r47 в Seedance 2.5 1080p", "норм"),
    it(K + "4-vezd-r47.mp4", "r47", "r45 + въезд без пересечения дороги", "норм", "вариант 3"),
    it(K + "4-vezd-r47-2.mp4", "r47-2", "повтор r47, бросок 2", "норм", "отбракован 27.11"),
    it(K + "4-vezd-r47-3.mp4", "r47-3", "повтор r47, бросок 3", "норм"),
    it(K + "4-vezd-r47-4.mp4", "r47-4", "повтор r47, бросок 4", "норм"),
    it(K + "4-vezd-kling.mp4", "r47", "Kling 4.0", "норм", "отбракован 27.11"),
    it(K + "4-vezd-magi2.mp4", "r47", "Higgsfield MAGI-2", "норм", "отбракован 27.11"),
    it(K + "4-vezd-r48.mp4", "r48", "рефы Nano Banana «кино»", "норм"),
    it(K + "4-vezd-r49.mp4", "r49", "согласованный въезд", "норм"),
    it(K + "4-vezd-r50.mp4", "r50", "дверь ниши в два этапа", "норм", "отбракован 27.11"),
    it(K + "4-vezd-r52.mp4", "r52", "шоты в свете «кино»", "норм"),
    it(K + "4-vezd-r53.mp4", "r53", "как r47, 11 с", "норм"),
    it(K + "4-vezd-r45.mp4", "r45", "рефы ровера и города", "норм"),
    it(K + "4-vezd-r44a.mp4", "r44-A", "камера A", "норм"),
    it(K + "4-vezd-r44b.mp4", "r44-B", "камера B", "норм"),
    it(K + "4-vezd-r43city.mp4", "r43", "реф - город", "норм"),
    it(K + "4-vezd-r43hub.mp4", "r43", "реф - хаб", "норм"),
    it(K + "4-vezd-r43rover.mp4", "r43", "реф - ровер", "норм"),
    it(K + "4-vezd-r43k.mp4", "r43", "Kling", "норм"),
    it(K + "4-vezd-r42.mp4", "r42", "Seedance 2.5, текст", "норм"),
    it(K + "4-vezd-r42d.mp4", "r42", "драфт, текст", "норм"),
    it(K + "4-vezd-r40s.mp4", "r40", "Seedance 480p", "норм"),
    it(K + "4-vezd-r40k.mp4", "r40", "Kling 720p", "норм"),
  ]})

batches.append({"title": "Въезд 25.11 (r38): сцена 4 из восьми роликов",
  "items": [it(S38 + f"{v}-4.mp4", "r38", f"ролик {v}, Dreamina Seedance 480p", "норм") for v in
            ["A", "B", "C", "D", "D2-1", "D2-2", "V1-1", "V1-2"]]})

# ---------- Мелкий ровер ----------
batches.append({"title": "Мелкий ровер · город 01.12 (r73-r75)",
  "note": "МЕЛКИЙ РОВЕР. Ровер уменьшали на 25-50%. r75 g2 принят 01.12, снят 02.12: клиент - «как лимузин», вернули прежний",
  "items": [
    it(o73 + "r73-gorod-sd-swap-k75-1080.mp4", "r73", "Swap -25% своей вклейкой, место старого залито дорогой", "мелкий (x0,75)",
       "Олег: «там блюр, отстой»"),
    it(R72 + "r73/gorod-sd-swap-plate-t1.mp4", "r73", "Swap -25% на чистую дорогу Krea Edit Video, проба, без звука", "мелкий (x0,75)"),
    it(R72 + "r73/gorod-sd-swap-plate.mp4", "r73", "Swap -25% на чистую дорогу, без звука", "мелкий (x0,75)"),
    it(R72 + "r73/gorod-sd-swap-plate2-t3.mp4", "r73", "Swap -25% на чистую дорогу, проба 2, без звука", "мелкий (x0,75)"),
    it(R72 + "r73/gorod-sd-swap-plate2.mp4", "r73", "Swap -25% на чистую дорогу, прогон 2, без звука", "мелкий (x0,75)"),
    it(o73 + "r73-gorod-sd-swap-plate-1080.mp4", "r73", "Swap -25% на чистую дорогу (plate3)", "мелкий (x0,75)",
       "Олег: «плохо, слева обрезано»"),
    it(o73 + "r73-gorod-sd-swap-plate4-1080.mp4", "r73", "plate4: силуэт по разнице с чистой дорогой, бок целый", "мелкий (x0,75)",
       "", prev=o73 + "r73-gorod-sd-swap-plate-1080.mp4"),
    it(o73 + "r74-gorod-v1-k60-1080.mp4", "r74", "генерация v1 уменьшена x0,6 при вклейке", "мелкий (x0,6 ≈ Swap -25%)",
       "Олег: «свечение… размер норм, можно больше на 10-15%»", prev=o73 + "r74-gorod-v1b-1080.mp4"),
    it(o73 + "r74-gorod-v1-k50-1080.mp4", "r74", "генерация v1 уменьшена x0,5", "мелкий (x0,5)",
       "", prev=o73 + "r74-gorod-v1b-1080.mp4"),
    it(o73 + "r74-gorod-v1-k68-1080.mp4", "r74", "v1 x0,68, без свечения края", "мелкий (x0,68)",
       "Олег: «опять косяки» (коробка тени)", prev=o73 + "r74-gorod-v1-k60-1080.mp4"),
    it(o73 + "r74-gorod-v1-k68b-1080.mp4", "r74", "v1 x0,68, тень без коробки", "мелкий (x0,68)",
       "Олег: «почему стал более узкий?»", prev=o73 + "r74-gorod-v1-k68-1080.mp4"),
    it(o73 + "r74-gorod-v1-k68w-1080.mp4", "r74", "v1 x0,68, растянут вширь x1,2", "мелкий (x0,68)",
       "", prev=o73 + "r74-gorod-v1-k68b-1080.mp4"),
    it(R72 + "r75/vid/g2.mp4", "r75", "сырой кроп: Krea Seedance 2.5 Start+End (GPT Image) + реф, без видео-образца", "мелкий (x0,6)",
       "форма держится, без свечения"),
    it(o73 + "r75-gorod-g2-1080.mp4", "r75", "g2: фон совмещён, вклеен только ровер", "мелкий (x0,6)",
       "принят 01.12 18:02, снят 02.12 («как лимузин»)", prev=o73 + "r74-gorod-v1-k60-1080.mp4"),
  ]})

batches.append({"title": "Мелкий ровер · въезд 30.11-02.12 (r72, r76)",
  "note": "МЕЛКИЙ РОВЕР. Клиент 02.12: во въезде ровер «еле заметный» - заменили на x1,7 и потом на nb-3",
  "items": [
    it(o73 + "r72-vezd-S2.mp4", "r72", "Dreamina Seedance 2.5 от стилла VEZD2-codex-2", "мелкий (~75% от vezd-S)",
       "в сборке 30.11"),
    it(o73 + "r72-vezd-S2-720.mp4", "r72", "Dreamina 720p по видео-рефу vezd-S2", "мелкий",
       "в журнале брак: чёрная крыша у ровера", prev=o73 + "r72-vezd-S2.mp4"),
    it(o73 + "r72-vezd-HQ-720.mp4", "r72", "Dreamina 720p от стилла Seedream HQ", "мелкий",
       "в сборках 30.11-01.12"),
    it(o73 + "r72-vezd-astra2-1080.mp4", "r72", "Topaz Astra 2 в Krea (апскейл HQ-720)", "мелкий",
       "очки у прохожей - выдумка Astra", prev=o73 + "r72-vezd-HQ-720.mp4"),
    it(VP + "vezd-HQ-precise25-1080-raw.mp4", "r76", "Starlight Precise 2.5 в Krea (апскейл HQ-720)", "мелкий",
       "", prev=o73 + "r72-vezd-HQ-720.mp4"),
  ]})

doc = {"title": "МТС 5G: ровер едет по городу и к дому - все варианты", "batches": batches}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)
n = sum(len(b["items"]) for b in batches)
print("batches", len(batches), "items", n)
for b in batches:
    print(len(b["items"]), b["title"])
print("missing", missing)
