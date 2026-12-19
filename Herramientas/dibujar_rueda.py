"""Dibuja La Rueda de la Fortuna (6 rayos, buje con cara) sobre el marco de una carta existente.
Uso: python dibujar_rueda.py carta_base.png salida.png
Toma el marco y las franjas de la carta base, borra el área central y dibuja la rueda con círculos perfectos."""
import sys, math
import numpy as np
from PIL import Image, ImageDraw

S = 4  # sobremuestreo para bordes suaves

def zona_central(img):
    a = np.array(img.convert("L")); h, w = a.shape
    franja = a[:, int(w * 0.1):int(w * 0.9)]
    oscuro = (franja < 100).mean(axis=1) > 0.9
    grupos, ini = [], None
    for y in range(h):
        if oscuro[y] and ini is None: ini = y
        if not oscuro[y] and ini is not None: grupos.append((ini, y - 1)); ini = None
    y0, y1 = grupos[1][1] + 1, grupos[-2][0] - 1          # entre las dos líneas gruesas
    fila = a[y0 + 15] < 100                                 # fila vacía junto a la línea: solo el marco izquierdo y derecho
    xs = np.where(fila)[0]
    izq = xs[xs < w // 2].max() + 1
    der = xs[xs > w // 2].min() - 1
    return y0, y1, izq, der

def dibujar(base, salida):
    im = Image.open(base).convert("RGB"); W, H = im.size
    y0, y1, x0, x1 = zona_central(im)
    d = ImageDraw.Draw(im); d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255))   # borra el centro
    cx, cy = W / 2, (y0 + y1) / 2 - 10
    R, anillo, rayo, buje = 365, 58, 46, 178
    m = Image.new("L", (W * S, H * S), 0); g = ImageDraw.Draw(m)
    def c(x, y, r, fill):  # círculo
        g.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=fill)
    c(cx, cy, R, 255); c(cx, cy, R - anillo, 0)                                  # anillo
    for ang in (90, 30, -30, -90, -150, 150):                                    # 6 rayos
        a = math.radians(ang); r_in = R - anillo / 2
        g.line([cx * S, cy * S, (cx + r_in * math.cos(a)) * S, (cy - r_in * math.sin(a)) * S], fill=255, width=int(rayo * S))
    c(cx, cy, buje, 255)                                                         # buje
    ojo, dx, dy = 30, 68, 48
    c(cx - dx, cy - dy, ojo, 0); c(cx + dx, cy - dy, ojo, 0)                     # ojos
    rs, ancho = 104, 22                                                           # sonrisa
    ysm = cy + 4
    g.arc([(cx - rs) * S, (ysm - rs) * S, (cx + rs) * S, (ysm + rs) * S], 24, 156, fill=0, width=int(ancho * S))
    rc = rs - ancho / 2                                                          # radio de la línea central del trazo
    for ang in (24, 156):                                                        # puntas redondeadas
        a = math.radians(ang)
        c(cx + rc * math.cos(a), ysm + rc * math.sin(a), ancho / 2, 0)
    m = m.resize((W, H), Image.LANCZOS)
    negro = Image.new("RGB", (W, H), (0, 0, 0))
    im.paste(negro, (0, 0), m)
    im.save(salida)

if __name__ == "__main__":
    dibujar(*sys.argv[1:3])
