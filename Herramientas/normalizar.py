"""Plantilla fija + normalización de tamaño. Propuesta: NO sustituye a 'finales/' hasta que el autor la apruebe.
Toma la figura central de cada imagen original (sin etiqueta), la recorta, la escala para que quepa en una caja óptica común
y la coloca en un marco idéntico para todo el mazo (franjas exactamente iguales). Después añade número y nombre.
Uso: python normalizar.py            -> escribe en finales_normalizadas/ y genera dos hojas de contacto
Parámetros (arriba): ANCHO_MAX = fracción del ancho útil, ALTO_MAX = fracción del alto del área central."""
import sys, json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageChops
sys.path.insert(0, str(Path(__file__).parent))
from etiquetar import lineas_divisorias, etiquetar

RAIZ = Path(__file__).resolve().parent.parent
W, H = 1024, 1536
MARCO, BANDA, RADIO, MARGEN = 26, 150, 72, 6        # grosor del marco/líneas, alto de cada franja, radio de esquina, margen exterior
ANCHO_MAX, ALTO_MAX = 0.75, 0.86
S = 4

def plantilla(salida=None):
    m = Image.new("L", (W * S, H * S), 0); g = ImageDraw.Draw(m)
    e, t = MARGEN, MARCO
    g.rounded_rectangle([e * S, e * S, (W - e) * S, (H - e) * S], radius=RADIO * S, fill=255)
    g.rounded_rectangle([(e + t) * S, (e + t) * S, (W - e - t) * S, (H - e - t) * S], radius=(RADIO - t) * S, fill=0)
    y_sup = e + t + BANDA                                   # línea superior
    y_inf = H - e - t - BANDA - t                           # línea inferior
    g.rectangle([e * S, y_sup * S, (W - e) * S, (y_sup + t) * S], fill=255)
    g.rectangle([e * S, y_inf * S, (W - e) * S, (y_inf + t) * S], fill=255)
    m = m.resize((W, H), Image.LANCZOS)
    im = Image.new("RGB", (W, H), (255, 255, 255)); im.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), m)
    zona = (e + t, y_sup + t, W - e - t, y_inf)             # x0, y0, x1, y1 del área central
    if salida: im.save(salida)
    return im, zona

def figura(ruta):
    im = Image.open(ruta).convert("L"); a = np.array(im); h, w = a.shape
    g = lineas_divisorias(im)
    y0, y1 = g[1][1] + 1, g[-2][0] - 1
    xs = np.where(a[y0 + 15] < 100)[0]
    xl, xr = xs[xs < w // 2].max() + 1, xs[xs > w // 2].min() - 1
    m = 8
    sub = a[y0 + m:y1 - m, xl + m:xr - m]
    ys, xx = np.where(sub < 160)
    rec = sub[ys.min():ys.max() + 1, xx.min():xx.max() + 1].astype(float)
    rec = np.clip((rec - 40) / (220 - 40), 0, 1) * 255          # blanquea los grises casi blancos del generador (evita halos)
    return Image.fromarray(rec.astype("uint8"))

def normalizar(ruta, superior, inferior, salida):
    base, (x0, y0, x1, y1) = plantilla()
    f = figura(ruta)
    esc = min(ANCHO_MAX * (x1 - x0) / f.width, ALTO_MAX * (y1 - y0) / f.height)
    f = f.resize((round(f.width * esc), round(f.height * esc)), Image.LANCZOS).convert("RGB")
    lienzo = Image.new("RGB", (W, H), (255, 255, 255))
    lienzo.paste(f, (round((x0 + x1 - f.width) / 2), round((y0 + y1 - f.height) / 2)))
    base = ImageChops.darker(base, lienzo)
    tmp = Path(salida).with_suffix(".tmp.png"); base.save(tmp)
    etiquetar(str(tmp), superior, inferior, str(salida)); tmp.unlink()
    return esc

def hoja(rutas, salida, cols=5, ancho=300):
    ims = [Image.open(r).convert("RGB") for r in rutas]
    alto = round(ancho * 1.5); filas = -(-len(ims) // cols); sep = 12
    h = Image.new("RGB", (cols * ancho + (cols + 1) * sep, filas * alto + (filas + 1) * sep), (200, 200, 200))
    for i, im in enumerate(ims):
        h.paste(im.resize((ancho, alto), Image.LANCZOS), (sep + (i % cols) * (ancho + sep), sep + (i // cols) * (alto + sep)))
    h.save(salida)

def main():
    datos = json.load(open(RAIZ / "tarot_bebe.json", encoding="utf-8"))
    out = RAIZ / "finales_normalizadas"; out.mkdir(exist_ok=True)
    cartas = sorted([c for c in datos["cartas"] if c["registro"]["estado"] != "pendiente"], key=lambda c: c["bebe"]["orden"])
    actuales, nuevas = [], []
    for c in cartas:
        r = c["registro"]; nombre = Path(r["archivo_final"]).name
        esc = normalizar(RAIZ / r["archivo_original"], c["etiqueta"]["superior"], c["etiqueta"]["inferior"], out / nombre)
        actuales.append(RAIZ / r["archivo_final"]); nuevas.append(out / nombre)
        print("%-3d %-24s escala x%.2f" % (c["bebe"]["orden"], c["nombre"], esc))
    hoja(actuales, RAIZ / "hoja_de_contacto_actual.png"); hoja(nuevas, RAIZ / "hoja_de_contacto_normalizada.png")

if __name__ == "__main__":
    main()
