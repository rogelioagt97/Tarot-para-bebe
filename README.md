# Cartas de Tarot para recién nacida (0 a 3 meses)

Set de 42 tarjetas de alto contraste basadas en el Tarot, generadas con IA y pensadas para mostrarse al bebé durante sus primeros 3 meses.

## Plan

| Fase | Semanas | Cartas | Ritmo | Colores |
|---|---|---|---|---|
| Blanco y negro | 1-7 (días 1-44) | 22 Arcanos Mayores | 1 carta cada 2 días | negro y blanco |
| Color | 7-13 (días 45-91) | 20 Arcanos Menores | 1 carta cada 2-3 días | rojo, amarillo, negro, blanco |
| Repaso | 13 en adelante | las 42 | rotar | según la fase |

Menores incluidos: As, Tres, Seis, Diez y Reina de cada palo (Bastos = rojo, Copas = amarillo, Espadas = negro y blanco, Oros = amarillo con estrella negra).

## Cómo mostrarlas

- A 20-30 cm del bebé, en momentos de alerta tranquila.
- Repetir la misma carta varias veces al día; leer en voz alta la frase de la carta (`frase_padres`).
- Papel mate (el brillante da reflejos), cartulina gruesa.

## Contenido de la carpeta

- `tarot_bebe.json`: las 78 cartas (texto original) + bloque `bebe` con símbolo, frase y prompts.
- `tarot_bebe_prompts.csv`: las 42 cartas en orden de presentación, con columnas de registro.
- `referencia/`: imagen de El Sol aprobada, usada como referencia de estilo.
- `originales/`: salidas del generador sin tocar.
- `finales/`: versiones aprobadas.
- `impresion/`: PDF por fase.
- `diario.md`: bitácora de cuándo se mostró cada carta y cómo reaccionó.

## Convención de nombres

`NN_id_nombre_vN.png`, por ejemplo `01_19_el-sol_v1.png`.
NN es el orden de presentación, id es el de la carta (0 a 77) y vN es la versión. Nunca se sobrescribe: la mejor versión se copia a `finales/`.

## Flujo de trabajo

1. Generar El Sol con el prompt maestro y guardarlo en `referencia/`.
2. Para cada carta, tomar `prompt_en` o `prompt_es` del CSV y usar la referencia como guía de estilo (misma seed si el generador lo permite).
3. Guardar el resultado en `originales/` con su nombre y anotar en el CSV: generador, modelo, seed, fecha y el prompt final si cambió.
4. Elegir la mejor versión, copiarla a `finales/` y anotarla en `version_elegida`.
5. Al terminar cada fase, exportar un PDF a `impresion/`.

## Parámetros de estilo (rellenar)

- Generador y modelo:
- Seed de la referencia:
- Resolución de salida: cuadrado, mínimo 2048 x 2048 px, PNG
- Prompt maestro blanco y negro: ver `tarot_bebe.json` > `proyecto` > `prompt_maestro`
- Prompt negativo: texto, letras, números, sombras, degradados, texturas, detalles finos, fondo gris

## Aprendizajes

- El amarillo sobre blanco casi no contrasta: conservar siempre el contorno negro grueso.
- Si una imagen sale cargada: "simplify to one element and thicken the outlines".

## Respaldo

Copia en la nube y una segunda copia física (disco o USB). Las imágenes no van a Git por su peso; el JSON, el CSV y los textos sí.
