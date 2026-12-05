"""Таблица: шаг на прыжке против медианы соседей (±4 кадра, без прыжков) до и после."""
import csv, numpy as np
def load(p, col):
    r = list(csv.DictReader(open(p))); return {int(x["frame"]): float(x[col]) for x in r}
src_lk, out_lk = load("lk_src.csv", "lk_dy"), load("lk_out.csv", "lk_dy")
src_d, out_d = load("dis_src.csv", "dis_top10_mag"), load("dis_out.csv", "dis_top10_mag")
dr_lk = load("lk_draft.csv", "lk_dy")
J = [20, 44, 68, 92, 116, 140, 164, 188]; ins = {20: 20, 44: 45, 68: 70, 92: 95, 116: 120, 140: 145, 164: 170, 188: 195}
print("jump | метрика | ДО: шаг / медиана соседей = x | драфт x | ПОСЛЕ: два полушага / медиана соседей = x")
for j in J:
    s, o, m = (src_lk, out_lk, "LK dy") if j >= 92 else (src_d, out_d, "DIS top10")
    nb = [s[k] for k in range(j-4, j+5) if k != j and k in s and k not in J and k not in (56, 57)]
    before = s[j] / np.median(nb)
    dr = ""
    if j >= 92:
        nbd = [dr_lk[k] for k in range(j-4, j+5) if k != j and k not in J]; dr = f"{dr_lk[j]/np.median(nbd):.2f}"
    k = ins[j]
    nbo = [o[i] for i in range(k-4, k+6) if i not in (k, k+1) and i in o]
    print(f"{j} | {m} | {s[j]:.2f} / {np.median(nb):.2f} = {before:.2f} | {dr} | {o[k]:.2f}, {o[k+1]:.2f} / {np.median(nbo):.2f} = {o[k]/np.median(nbo):.2f}, {o[k+1]/np.median(nbo):.2f}")
