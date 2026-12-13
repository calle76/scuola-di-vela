import xlrd, math, sys
b = xlrd.open_workbook(str(__import__('pathlib').Path(__file__).resolve().parents[2] / 'fonti-pdf/onde-88/Keuning_2006_coefficienti_RAW_CC0.xls'))
def parse(sh):
    D = {}; fn = None; hd = None; wl = None
    for r in range(sh.nrows):
        row = [sh.cell_value(r, c) for c in range(sh.ncols)]
        if isinstance(row[1], str) and row[1].startswith('Fn='): fn = float(row[1][3:])
        if isinstance(row[0], str) and row[0].startswith('a='):
            hd = int(row[0][2:]); wl = [x for x in row[2:] if x != '']
        if isinstance(row[1], str) and len(row[1]) == 2 and row[1][0] == 'a' and row[1][1].isdigit():
            D.setdefault((fn, hd), {})[int(row[1][1])] = [x for x in row[2:2 + len(wl)]]; D[(fn, hd)]['wl'] = wl
    return D
S = {name: parse(b.sheet_by_name(name)) for name in b.sheet_names()}
def rao(sheet, fn, hd, LV, LB, BT, Cp):
    d = S[sheet][(fn, hd)]; out = []
    for i, w in enumerate(d['wl']):
        a = [d[k][i] for k in range(10)]
        f = a[0] + a[1]*LV + a[2]*LV**2 + a[3]*LV**3 + a[4]*LB + a[5]*LB**2 + a[6]*BT + a[7]*Cp + a[8]*Cp**2 + a[9]*Cp**3
        out.append((w, f))
    return out
def interp(pts, x):
    if x <= pts[0][0]: return pts[0][1]
    if x >= pts[-1][0]: return pts[-1][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1: return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
def jonswap(w, Hs, Tp, g=3.3):
    wp = 2*math.pi/Tp; s = 0.07 if w <= wp else 0.09
    a = math.exp(-(w - wp)**2 / (2 * s**2 * wp**2))
    return 5/16 * Hs**2 * wp**4 / w**5 * math.exp(-1.25 * (wp/w)**4) * (1 - 0.287*math.log(g)) * g**a
if __name__ == '__main__':
    print(sorted({k[0] for k in S['kyy=0.25L']}), sorted({k[1] for k in S['kyy=0.25L']}))
