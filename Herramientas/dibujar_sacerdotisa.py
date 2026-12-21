"""Dibuja La Sacerdotisa (dos columnas y luna creciente en forma de cuna) sobre el marco de una carta existente.
Uso: python dibujar_sacerdotisa.py carta_base.png salida.png
Columnas altas con esquinas redondeadas (una negra, otra blanca con contorno grueso) y una luna con puntas redondeadas."""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dibujar_rueda import zona_central

S = 4

def abrir(mask, r):
    """Apertura morfológica con disco de radio r: redondea las puntas afiladas."""
    m = mask > 127
    er = ndimage.distance_transform_edt(m) > r
    di = ndimage.distance_transform_edt(~er) <= r
    return di

def dibujar(base, salida):
    im = Image.open(base).convert("RGB"); W, H = im.size
    y0, y1, x0, x1 = zona_central(im)
    d = ImageDraw.Draw(im); d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255))
    cx, cy = W / 2, (y0 + y1) / 2
    m = Image.new("L", (W * S, H * S), 0); g = ImageDraw.Draw(m)
    def rr(a, b, c, e, r, fill=255): g.rounded_rectangle([a * S, b * S, c * S, e * S], radius=r * S, fill=fill)
    # columnas
    ancho, alto, sep = 130, 760, 600                      # separación entre ejes de columnas
    top = cy - alto / 2; bot = cy + alto / 2
    xl = cx - sep / 2 - ancho / 2; xr = cx + sep / 2 - ancho / 2
    rr(xl, top, xl + ancho, bot, 40)                                    # izquierda: negra sólida
    rr(xr, top, xr + ancho, bot, 40); rr(xr + 36, top + 36, xr + ancho - 36, bot - 36, 16, fill=0)   # derecha: contorno grueso
    # luna creciente (cuna), con puntas redondeadas
    lm = Image.new("L", (W * S, H * S), 0); lg = ImageDraw.Draw(lm)
    R, r_in, dy = 190, 158, -78
    lcy = cy - 10
    lg.ellipse([(cx - R) * S, (lcy - R) * S, (cx + R) * S, (lcy + R) * S], fill=255)
    lg.ellipse([(cx - r_in) * S, (lcy + dy - r_in) * S, (cx + r_in) * S, (lcy + dy + r_in) * S], fill=0)
    caja = (int((cx - R - 20) * S), int((lcy - R - 20) * S), int((cx + R + 20) * S), int((lcy + R + 20) * S))
    zona = np.array(lm.crop(caja))
    red = abrir(zona, 22 * S)                                           # radio de redondeo de las puntas: 22 px
    lm.paste(Image.fromarray((red * 255).astype("uint8")), caja)
    mask = np.maximum(np.array(m), np.array(lm))
    mask = Image.fromarray(mask).resize((W, H), Image.LANCZOS)
    im.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), mask)
    im.save(salida)

if __name__ == "__main__":
    dibujar(*sys.argv[1:3])
