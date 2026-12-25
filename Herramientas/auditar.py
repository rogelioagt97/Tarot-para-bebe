"""Auditoría medible de las cartas generadas (usa las imágenes SIN etiqueta de 'originales/').
Uso: python auditar.py [ancho_cm_impreso]      (por defecto 15 cm de ancho; la carta mide el doble de alto x 1.5)
Mide, por carta: franjas, ocupación de la figura, separación al marco y grosor del trazo, y los convierte a mm.
Reglas de referencia (criterio de producción, no médico): figura entre 55 y 75 % del ancho útil, separación al marco >= 5 mm,
trazo de contorno >= 5 mm. El grosor solo es significativo en cartas con contorno; en figuras sólidas se marca 'n/a'."""
import sys, json, csv
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, str(Path(__file__).parent))
from etiquetar import lineas_divisorias

RAIZ = Path(__file__).resolve().parent.parent

def medir(ruta, ancho_cm):
    im = Image.open(ruta).convert("L"); a = np.array(im); H, W = a.shape
    g = lineas_divisorias(im)
    y0, y1 = g[1][1] + 1, g[-2][0] - 1
    xs = np.where(a[y0 + 15] < 100)[0]
    xl, xr = xs[xs < W // 2].max() + 1, xs[xs > W // 2].min() - 1
    m = 8
    zona = a[y0 + m:y1 - m, xl + m:xr - m] < 100
    ys, xx = np.where(zona)
    bx0, bx1, by0, by1 = xx.min() + xl + m, xx.max() + xl + m, ys.min() + y0 + m, ys.max() + y0 + m
    mm = ancho_cm * 10 / W
    gap = min(bx0 - xl, xr - bx1, by0 - y0, y1 - by1)
    # grosor del trazo: crestas de la transformada de distancia en lo que queda al quitar las masas gruesas
    edt = ndimage.distance_transform_edt(zona)
    r = 50
    abierto = ndimage.distance_transform_edt(~(ndimage.distance_transform_edt(zona) > r)) <= r
    trazos = zona & ~abierto
    trazo = None
    if trazos.sum() > 0.03 * zona.sum():
        cresta = trazos & (edt == ndimage.maximum_filter(edt, size=7))
        t = 2 * edt[cresta]
        if len(t) > 50: trazo = float(np.median(t)) * mm
    return dict(banda_sup_px=g[1][0] - (g[0][1] + 1), banda_inf_px=g[-1][0] - (g[-2][1] + 1),
                ancho_pct=100 * (bx1 - bx0) / (xr - xl), alto_pct=100 * (by1 - by0) / (y1 - y0),
                sep_marco_mm=gap * mm, trazo_mm=trazo)

def main(ancho_cm=15.0):
    datos = json.load(open(RAIZ / "tarot_bebe.json", encoding="utf-8"))
    filas = []
    for c in datos["cartas"]:
        r = c["registro"]
        if r["estado"] == "pendiente" or not r["archivo_original"]: continue
        ruta = RAIZ / r["archivo_original"]
        if not ruta.exists(): continue
        d = medir(ruta, ancho_cm); d.update(orden=c["bebe"]["orden"], carta=c["nombre"], version=r["version"])
        d["avisos"] = ", ".join(x for x, ok in [
            ("ancho fuera de 55-75 %", 55 <= d["ancho_pct"] <= 75),
            ("separación < 5 mm", d["sep_marco_mm"] >= 5),
            ("trazo < 5 mm", d["trazo_mm"] is None or d["trazo_mm"] >= 5)] if not ok)
        filas.append(d)
    filas.sort(key=lambda f: f["orden"])
    cols = ["orden", "carta", "version", "banda_sup_px", "banda_inf_px", "ancho_pct", "alto_pct", "sep_marco_mm", "trazo_mm", "avisos"]
    with open(RAIZ / "auditoria.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f); w.writerow(cols)
        for d in filas: w.writerow([("%.1f" % d[c]) if isinstance(d[c], float) else ("" if d[c] is None else d[c]) for c in cols])
    print(f"Impreso a {ancho_cm:g} cm de ancho\n")
    print("%-3s %-24s %-4s %-9s %-6s %-6s %-9s %-8s %s" % ("#", "carta", "ver", "franjas", "ancho", "alto", "sep.marco", "trazo", "avisos"))
    for d in filas:
        print("%-3d %-24s %-4s %3d/%-5d %5.0f%% %5.0f%% %6.1f mm %6s   %s" % (d["orden"], d["carta"], d["version"], d["banda_sup_px"], d["banda_inf_px"],
              d["ancho_pct"], d["alto_pct"], d["sep_marco_mm"], "n/a" if d["trazo_mm"] is None else "%.1f mm" % d["trazo_mm"], d["avisos"]))

if __name__ == "__main__":
    main(float(sys.argv[1]) if len(sys.argv) > 1 else 15.0)
