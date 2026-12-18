"""Añade número romano (arriba) y nombre (abajo) a una carta generada sin texto.
Uso: python etiquetar.py entrada.png "XVIII" "LA LUNA" salida.png
Detecta las dos líneas horizontales gruesas que separan las franjas y centra el texto en cada una."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FUENTE = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def lineas_divisorias(img):
    a = np.array(img.convert("L")); h, w = a.shape
    franja = a[:, int(w * 0.1):int(w * 0.9)]
    oscuro = (franja < 100).mean(axis=1) > 0.9
    grupos, ini = [], None
    for y in range(h):
        if oscuro[y] and ini is None: ini = y
        if not oscuro[y] and ini is not None: grupos.append((ini, y - 1)); ini = None
    if ini is not None: grupos.append((ini, h - 1))
    return grupos, h

def etiquetar(entrada, superior, inferior, salida):
    im = Image.open(entrada).convert("RGB"); W, H = im.size
    grupos, _ = lineas_divisorias(im)
    # marco superior = primer grupo, línea 1 = segundo; línea 2 = penúltimo, marco inferior = último
    marco_sup, linea_sup, linea_inf, marco_inf = grupos[0], grupos[1], grupos[-2], grupos[-1]
    banda_sup = (marco_sup[1] + 1, linea_sup[0] - 1)
    banda_inf = (linea_inf[1] + 1, marco_inf[0] - 1)
    d = ImageDraw.Draw(im)
    def centrar(texto, banda, relleno):
        alto = min(banda_sup[1] - banda_sup[0], banda_inf[1] - banda_inf[0])
        tam = int(alto * relleno)
        f = ImageFont.truetype(FUENTE, tam)
        sp = max(4, tam // 8)
        anchos = [d.textlength(c, font=f) for c in texto]
        total = sum(anchos) + sp * (len(texto) - 1)
        # reducir si no cabe a lo ancho
        while total > W * 0.8 and tam > 20:
            tam -= 4; f = ImageFont.truetype(FUENTE, tam); sp = max(4, tam // 8)
            anchos = [d.textlength(c, font=f) for c in texto]; total = sum(anchos) + sp * (len(texto) - 1)
        x = (W - total) / 2
        # centrar verticalmente por la caja real de las letras
        caja = d.textbbox((0, 0), texto, font=f)
        y = (banda[0] + banda[1]) / 2 - (caja[1] + caja[3]) / 2
        for c, w in zip(texto, anchos):
            d.text((x, y), c, font=f, fill=(0, 0, 0)); x += w + sp
    # mismo tamaño en ambas franjas: el de la más baja
    relleno = 0.55
    centrar(superior, banda_sup, relleno)
    centrar(inferior, banda_inf, relleno)
    im.save(salida)
    return banda_sup, banda_inf, (W, H)

if __name__ == "__main__":
    print(etiquetar(*sys.argv[1:5]))
