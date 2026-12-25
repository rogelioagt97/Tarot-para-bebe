# Tarot para Bebé — Guía de dirección de arte (v2)

Basada en el script "DAN Design Intelligence" de Rogelio González. Esta versión mantiene sus principios y corrige los puntos que no coincidían con el estado real del proyecto (revisado el 2026-12-18).

## Cambios respecto al script original

1. **Alcance.** El script dice "22 arcanos mayores". El plan vigente es de **42 cartas**: 22 Mayores (fase 1) + 20 Menores (fase 2), con otros 36 Menores como ampliación posterior. La fase 2 está marcada abajo como *propuesta pendiente de autorización*.
2. **Color.** El script prohíbe todo color. Eso es válido para la fase 1 (blanco y negro). Para la fase 2 se había planteado rojo y amarillo siempre con contorno negro grueso. Queda como decisión abierta.
3. **Franjas iguales.** El script exige franjas exactamente iguales. En la práctica las cartas actuales tienen la superior más baja (unos 112 px frente a 167 px de 1536). Se documenta la realidad y se deja pendiente igualarlas en lote.
4. **Generación de imágenes.** El script asume una herramienta de generación. Aquí el flujo real es: el usuario genera la imagen en su generador y la exporta; el asistente redacta los prompts, evalúa, etiqueta y, cuando el generador falla con una forma, la dibuja con código.
5. **Referencias aprobadas.** La lista tenía 10 cartas; ahora son 14.
6. **Rostros.** Se añade la regla de las caras, que estaba implícita en las referencias.
7. **Estados.** Se añade la equivalencia entre los estados del script y los del registro.

## 1. Propósito y límites

- Mazo de cartas de alto contraste inspiradas en el Tarot para mostrar a una recién nacida; proyecto familiar, artístico y educativo.
- No se afirman beneficios cognitivos, terapéuticos ni neurológicos demostrados. No es un tratamiento ni una herramienta de diagnóstico.
- El significado del arcano se transmite con la voz de los adultos (campo `frase_padres`), no con la imagen.

## 2. Sistema visual oficial (fase 1: Mayores)

- Vertical 2:3, mínimo 1000×1500 px, PNG. Fondo blanco puro, marco negro grueso con esquinas redondeadas.
- Franja blanca arriba (número romano) y abajo (nombre en español), separadas del centro por líneas negras gruesas. Objetivo: franjas iguales (pendiente).
- Solo negro y blanco. Formas sólidas, contornos gruesos y uniformes, curvas redondeadas, simetría cuando corresponda.
- **Rostros:** las figuras sólidas llevan una cara mínima (dos puntos blancos y una sonrisa curva blanca). Sin cara solo cuando está justificado: el corazón de Los Enamorados, las columnas y la luna de La Sacerdotisa, y las ruedas de El Carro.
- Prohibido: sombras, degradados, texturas, grises, líneas finas, pestañas, detalles realistas y decoración sin función. No añadir banderas, flores, estrellas, coronas ni personajes por motivos decorativos.
- Rotulación añadida después con `herramientas/etiquetar.py`: mismo tamaño de letra en todo el mazo; el nombre pasa a dos líneas solo si no cabe.

## 3. Fase 2 — Menores (propuesta, pendiente de autorización)

- 20 cartas: As, Tres, Seis, Diez y Reina de cada palo. Números con objetos grandes; figuras con un símbolo simple.
- Color por palo con contorno negro grueso: Bastos rojo, Copas amarillo, Oros amarillo con estrella negra, Espadas negro y blanco.
- Los otros 36 Menores quedan como ampliación para cuando termine la fase 1.

## 4. Proceso por carta

A. Concepto (significado y símbolo central) → B. Diferenciación respecto a las cartas ya hechas → C. Prompt en inglés y español → D. Generación por el usuario (o dibujo con código si el generador no da una forma limpia) → E. Evaluación (geometría, elementos no pedidos, proporciones, parecido con otras cartas) → F. Registro (archivo, versión, estado).

Una carta no se da por guardada, etiquetada o incluida en el zip hasta que esa operación se haya hecho realmente.

## 5. Control de coherencia

Para cada carta nueva: ¿silueta distinta?, ¿repite un símbolo?, ¿mismo nivel de simplicidad?, ¿figura entre el 65 % y el 85 % del ancho?, ¿contraste máximo?, ¿se reconoce a primera vista?, ¿parece del mismo mazo? Si una propuesta es inferior a otra, se dice. No se aprueba una imagen solo para complacer.

## 6. Estados editoriales

| Estado del script | Estado en el registro |
|---|---|
| Concepto | pendiente |
| En desarrollo / Candidata | generada (en revisión) |
| Aprobada | generada (aprobada; se indica en las notas) |
| Descartada | carpeta `descartadas/` |

## 7. Cartas aprobadas y candidatas (fase 1)

| # | Carta | Versión | Origen | Nota |
|---|---|---|---|---|
| 1 | El Sol (XIX) | v1 | generador | referencia de estilo |
| 2 | La Luna (XVIII) | v2 | generador | media luna recortada; figura al 63 % del ancho |
| 3 | La Estrella (XVII) | v1 | generador | 8 puntas, 7 puntos |
| 4 | El Mundo (XXI) | v1 | generador | aro con corazón |
| 5 | La Rueda de la Fortuna (X) | v3 | código | 6 rayos, buje con cara |
| 6 | El Loco (0) | v1 | generador | personaje redondo dando un paso |
| 7 | El Mago (I) | v3 | mixto | estrella del generador, mano dibujada con código |
| 8 | La Sacerdotisa (II) | v2 | código | columnas negra y blanca, luna en cuna |
| 9 | La Emperatriz (III) | v1 | generador | corazón con corona sólida |
| 10 | El Emperador (IV) | v1 | generador | cuadrado con corona de contorno |
| 11 | El Hierofante (V) | v1 | generador | llave vertical; figura estrecha (36 %) |
| 12 | Los Enamorados (VI) | v1 | generador | corazón y dos círculos, uno sólido y otro de contorno |
| 13 | El Carro (VII) | v1 | generador | versión sencilla; la del toldo y la bandera se descartó |
| 14 | La Fuerza (VIII) | v1 | generador | cara de león con melena de festones |
| 15 | El Ermitaño (IX) | v1 | generador | aprobada con reservas: la llama parece una gota y el asa cerrada recuerda un frasco |
| 15 | El Ermitaño (IX) | v1 | generador | **candidata**: la linterna puede leerse como frasco y la llama como gota |

## 8. Decisiones editoriales

- **El Carro** conserva la versión sencilla, sin toldo ni bandera: la alternativa añadía detalle fino y se alejaba del lenguaje del mazo.
- **La Rueda, La Sacerdotisa y la mano de El Mago** se dibujaron con código porque el generador no lograba círculos exactos ni una mano limpia. Los scripts están en `herramientas/`.
- Cada carta registra generador, modelo, seed e id de generación solo cuando se conocen; si no, consta "No verificado". La seed y el id de generación no son lo mismo.

## 9. Pendientes

- Igualar las franjas de todas las cartas.
- Normalizar tamaños de figura (La Luna al 63 % y El Hierofante al 36 % son los extremos).
- Valorar engrosar el contorno de la corona de El Emperador.
- Decidir y autorizar la fase 2 (color).
- Decidir si El Ermitaño se aprueba o se mejora (llama más reconocible).
- Cartas restantes de la fase 1: XI, XII, XIII, XIV, XV, XVI, XX.
