"""Añade número romano (arriba) y nombre (abajo) a una carta generada sin texto.
Uso: python etiquetar.py entrada.png "XVIII" "LA LUNA" salida.png
Detecta las dos líneas horizontales gruesas que separan las franjas y centra el texto en cada una.
Tamaño estándar para todo el mazo; si el nombre no cabe en una línea, lo parte en dos."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FUENTE = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
ANCHO_MAX = 0.80   # fracción del ancho de la carta que puede ocupar el texto


def lineas_divisorias(img):
    a = np.array(img.convert("L")); h, w = a.shape
    franja = a[:, int(w * 0.1):int(w * 0.9)]
    oscuro = (franja < 100).mean(axis=1) > 0.9
    grupos, ini = [], None
    for y in range(h):
        if oscuro[y] and ini is None: ini = y
        if not oscuro[y] and ini is not None: grupos.append((ini, y - 1)); ini = None
    if ini is not None: grupos.append((ini, h - 1))
    return grupos


def etiquetar(entrada, superior, inferior, salida):
    im = Image.open(entrada).convert("RGB"); W, H = im.size
    g = lineas_divisorias(im)
    banda_sup = (g[0][1] + 1, g[1][0] - 1)      # entre el marco superior y la primera línea
    banda_inf = (g[-2][1] + 1, g[-1][0] - 1)    # entre la segunda línea y el marco inferior
    d = ImageDraw.Draw(im)
    alto = min(banda_sup[1] - banda_sup[0], banda_inf[1] - banda_inf[0])
    tam = int(min(alto * 0.55, W * 0.06))        # tamaño estándar del mazo (no crece aunque las franjas sean más altas)

    def medir(texto, t):
        f = ImageFont.truetype(FUENTE, t); sp = max(4, t // 8)
        anchos = [d.textlength(c, font=f) for c in texto]
        return f, sp, anchos, sum(anchos) + sp * (len(texto) - 1)

    def dibujar(texto, t, cy):
        f, sp, anchos, total = medir(texto, t)
        x = (W - total) / 2
        caja = d.textbbox((0, 0), texto, font=f)
        y = cy - (caja[1] + caja[3]) / 2
        for c, w in zip(texto, anchos):
            d.text((x, y), c, font=f, fill=(0, 0, 0)); x += w + sp

    def partir(texto):
        palabras = texto.split()
        mejor = None
        for i in range(1, len(palabras)):
            a, b = " ".join(palabras[:i]), " ".join(palabras[i:])
            ancho = max(medir(a, tam)[3], medir(b, tam)[3])
            if mejor is None or ancho < mejor[0]: mejor = (ancho, a, b)
        return mejor[1], mejor[2]

    # superior: una línea al tamaño estándar
    dibujar(superior, tam, (banda_sup[0] + banda_sup[1]) / 2)
    cy = (banda_inf[0] + banda_inf[1]) / 2
    if medir(inferior, tam)[3] <= W * ANCHO_MAX:
        dibujar(inferior, tam, cy)
    else:
        a, b = partir(inferior)
        t2 = tam
        while t2 > 20 and (max(medir(a, t2)[3], medir(b, t2)[3]) > W * ANCHO_MAX or 2.3 * t2 > (banda_inf[1] - banda_inf[0]) * 0.9):
            t2 -= 2
        sep = t2 * 0.62
        dibujar(a, t2, cy - sep); dibujar(b, t2, cy + sep)
    im.save(salida)
    return banda_sup, banda_inf, (W, H)


if __name__ == "__main__":
    print(etiquetar(*sys.argv[1:5]))
