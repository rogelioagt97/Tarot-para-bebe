"""Sustituye la mano de El Mago por una mano geométrica dibujada con código (cuatro dedos iguales y pulgar),
conservando la estrella, el marco y las franjas de la imagen base.
Uso: python dibujar_mano_mago.py carta_base.png salida.png"""
import sys, math
from PIL import Image, ImageDraw
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dibujar_rueda import zona_central

S = 4

def dibujar(base, salida):
    im = Image.open(base).convert("RGB"); W, H = im.size
    y0, y1, x0, x1 = zona_central(im)
    d = ImageDraw.Draw(im); d.rectangle([x0, 801, x1, y1], fill=(255, 255, 255))   # borra la mano (la estrella queda arriba)
    m = Image.new("L", (W * S, H * S), 0); g = ImageDraw.Draw(m)
    def rr(a, b, c, e, r, esq=(True, True, True, True)): g.rounded_rectangle([a * S, b * S, c * S, e * S], radius=r * S, fill=255, corners=esq)
    def cap(p, q, w):                                   # cápsula entre dos puntos
        g.line([p[0] * S, p[1] * S, q[0] * S, q[1] * S], fill=255, width=int(w * S))
        for x, y in (p, q): g.ellipse([(x - w / 2) * S, (y - w / 2) * S, (x + w / 2) * S, (y + w / 2) * S], fill=255)
    cx = W / 2 + 35                                     # la mano va algo a la derecha para compensar el pulgar
    ancho, hueco = 116, 22
    mitad = (4 * ancho + 3 * hueco) / 2                  # medio ancho del bloque de dedos
    palma_izq, palma_der, palma_sup, palma_inf = cx - mitad, cx + mitad, 985, 1240
    rr(palma_izq, palma_sup, palma_der, palma_inf, 150, (False, False, True, True))      # palma (solo abajo redondeada)
    inicio = cx - (4 * ancho + 3 * hueco) / 2
    puntas = [880, 850, 868, 915]                                                         # índice, medio, anular, meñique
    gaps = []
    for i, tip in enumerate(puntas):
        xa = inicio + i * (ancho + hueco)
        rr(xa, tip, xa + ancho, 1040, ancho / 2)                                          # dedo (punta redondeada)
        if i < 3: gaps.append(xa + ancho + hueco / 2)
    cap((cx - 205, 1125), (cx - 330, 1010), ancho)                                         # pulgar
    for gx in gaps:                                                                        # ranuras entre dedos con fondo redondeado
        g.line([gx * S, 1022 * S, gx * S, 860 * S], fill=0, width=int(hueco * S))
        g.ellipse([(gx - hueco / 2) * S, (1022 - hueco / 2) * S, (gx + hueco / 2) * S, (1022 + hueco / 2) * S], fill=0)
    m = m.resize((W, H), Image.LANCZOS)
    im.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), m)
    im.save(salida)

if __name__ == "__main__":
    dibujar(*sys.argv[1:3])
