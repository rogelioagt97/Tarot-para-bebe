# Cartas de Tarot para recién nacida (0 a 3 meses)

Set de 42 tarjetas de alto contraste basadas en el Tarot, generadas con IA y pensadas para mostrarse al bebé durante sus primeros 3 meses. Cada carta lleva su número romano y su nombre para mantener el orden del mazo.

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
- `descartadas/`: intentos que no se usaron (se conservan por si sirven de referencia).
- `finales/`: versiones aprobadas.
- `impresion/`: PDF por fase.
- `herramientas/construir_proyecto.py`: FUENTE ÚNICA DE VERDAD. Genera `tarot_bebe.json` y `tarot_bebe_prompts.csv`; no se editan a mano.
- `herramientas/auditar.py`: mide franjas, ocupación, separación al marco y grosor del trazo de cada carta (`python herramientas/auditar.py 15`).
- `herramientas/normalizar.py`: propone una plantilla fija (franjas iguales y caja óptica común) en `finales_normalizadas/`, con dos hojas de contacto.
- `docs/`: guía de dirección de arte y símbolos pendientes.
- `herramientas/etiquetar.py`: añade número romano y nombre a una carta generada sin texto (`python etiquetar.py entrada.png "XVIII" "LA LUNA" salida.png`; requiere Python y Pillow). Usa el mismo tamaño de letra en todo el mazo y parte el nombre en dos líneas si es largo.
- `herramientas/dibujar_rueda.py`: dibuja La Rueda de la Fortuna con código (círculos exactos) sobre el marco de una carta existente.
- `herramientas/dibujar_mano_mago.py`: sustituye la mano de El Mago por una geométrica dibujada con código.
- `herramientas/dibujar_sacerdotisa.py`: dibuja La Sacerdotisa con código (columnas y luna con puntas redondeadas).
- `diario.md`: bitácora de cuándo se mostró cada carta y cómo reaccionó.

## Criterio de parada

Si el bebé aparta la mirada, bosteza, se queja o se inquieta, se termina la sesión aunque toque esa carta. Las sesiones son cortas (unos segundos o pocos minutos), siempre con la voz del adulto y una pausa para esperar su respuesta. Las cartas son un ritual de mirada y voz; no se atribuyen beneficios de desarrollo demostrados.

## Formato de la carta

- Vertical 2:3 (mínimo 1024 x 1536 px), PNG, marco negro grueso con esquinas redondeadas.
- Franja vacía arriba (número romano) y abajo (nombre), separadas del centro por una línea negra gruesa.
- El generador produce la carta **sin texto**; el número y el nombre se añaden después, en lote, con una misma tipografía (campos `etiqueta.superior` y `etiqueta.inferior` del JSON).
- Menores: As = I, 2 a 10 = II a X, Sota = XI, Caballero = XII, Reina = XIII, Rey = XIV.

## Convención de nombres

`NN_id_nombre_vN.png`, por ejemplo `01_19_el-sol_v1.png`.
NN es el orden de presentación, id es el de la carta (0 a 77) y vN es la versión. Nunca se sobrescribe: la mejor versión se copia a `finales/`.

## Flujo de trabajo

1. Generar El Sol con el prompt maestro y guardarlo en `referencia/`.
2. Para cada carta, tomar `prompt_en` o `prompt_es` del CSV y usar la referencia como guía de estilo (misma seed si el generador lo permite).
3. Guardar el resultado en `originales/` con su nombre y anotar el registro (ver abajo).
4. Añadir número romano y nombre a la imagen, guardarla en `finales/` y anotar `version_elegida`.
5. Al terminar cada fase, exportar un PDF a `impresion/`.

## Registro de cada imagen

El JSON (`registro`) y el CSV guardan, por carta: estado (pendiente, generada, aprobada), archivo original y final, generador, modelo, seed, id de generación, resolución, formato, versión, fecha, prompt usado y notas.
La seed y el identificador de generación no son lo mismo: si el generador no muestra la seed, se deja vacía en lugar de inventarla. Si un dato no se puede verificar, se anota "No verificado".

## Parámetros de estilo (rellenar)

- Generador y modelo:
- Seed de la referencia:
- Resolución de salida: vertical 2:3, mínimo 1024 x 1536 px, PNG
- Prompt maestro blanco y negro: ver `tarot_bebe.json` > `proyecto` > `prompt_maestro`
- Prompt negativo: text, letters, numbers, thin lines, flowers, eyelashes, fine details, shadows, gradients, gray background

## Aprendizajes

- El amarillo sobre blanco casi no contrasta: conservar siempre el contorno negro grueso.
- Si una imagen sale cargada: "simplify to one element and thicken the outlines".

## Respaldo

Copia en la nube y una segunda copia física (disco o USB). Las imágenes (menos de 1 MB cada una) sí se guardan en el repositorio; la copia en la nube sigue siendo el segundo respaldo.
