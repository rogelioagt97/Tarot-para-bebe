"""FUENTE ÚNICA DE VERDAD del proyecto.
Este script contiene los textos de las 78 cartas, los símbolos, las frases para padres y el registro de producción
de cada imagen, y genera tarot_bebe.json y tarot_bebe_prompts.csv. No editar el JSON ni el CSV a mano:
se cambia aquí y se vuelve a ejecutar (python herramientas/construir_proyecto.py)."""
import json, csv, os
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent   # raíz del proyecto (carpeta que contiene herramientas/)

# ---------- ARCANOS MAYORES: (nombre, palabras_clave, descripcion, elemento, correspondencia, ilustracion) ----------
MAYORES = [
("El Loco", ["inicio","libertad","espontaneidad","fe","riesgo"], "Representa nuevos comienzos, la inocencia y la confianza en el camino. Invita a dar el primer paso sin miedo.", "Aire", "Urano", "Un joven caminando al borde de un precipicio, con un hatillo al hombro, una rosa blanca en la mano y un perro blanco a sus pies, bajo un sol brillante."),
("El Mago", ["manifestación","poder","habilidad","acción","voluntad"], "Simboliza el poder de crear y manifestar. Tienes todas las herramientas necesarias para lograr tus objetivos.", "Aire", "Mercurio", "Un hombre de pie ante una mesa con cuatro objetos sagrados (copa, espada, basto y oro), con un brazo levantado señalando al cielo y el otro hacia la tierra, sobre su cabeza el símbolo del infinito."),
("La Sacerdotisa", ["intuición","misterio","sabiduría","inconsciente","secretos"], "Habla de la sabiduría interior, la intuición y lo que aún no se revela. Escucha tu voz interna.", "Agua", "Luna", "Una mujer sentada entre dos columnas, una negra y una blanca, con un pergamino en el regazo, una luna creciente a sus pies y un velo con granadas detrás de ella."),
("La Emperatriz", ["abundancia","fertilidad","creatividad","naturaleza","cuidado"], "Representa la abundancia, la creatividad y el cuidado. Es un momento de crecimiento y prosperidad.", "Tierra", "Venus", "Una mujer coronada de estrellas, sentada en un trono con cojines, sosteniendo un cetro, rodeada de trigo maduro y un río, con el símbolo de Venus a su lado."),
("El Emperador", ["autoridad","estructura","estabilidad","poder","orden"], "Simboliza el orden, la autoridad y la estabilidad. Es momento de establecer límites y estructuras.", "Fuego", "Aries", "Un hombre barbado sentado en un trono de piedra con cabezas de carnero, sosteniendo un cetro y un globo, con montañas áridas detrás de él."),
("El Hierofante", ["tradición","enseñanza","espiritualidad","conformidad","guía"], "Representa la tradición, la enseñanza y las creencias. Busca guía en lo establecido o comparte tu sabiduría.", "Tierra", "Tauro", "Un sumo sacerdote sentado entre dos columnas, con una triple corona, bendiciendo con una mano y sosteniendo un báculo con la otra, ante dos discípulos arrodillados."),
("Los Enamorados", ["amor","elección","unión","armonía","valores"], "Habla de elecciones importantes, relaciones y armonía. Sigue tus valores y tu corazón.", "Aire", "Géminis", "Un hombre y una mujer desnudos bajo un sol radiante, con el arcángel Rafael flotando arriba, un árbol con una serpiente junto a la mujer y un árbol con doce llamas junto al hombre."),
("El Carro", ["victoria","voluntad","control","determinación","avance"], "Simboliza el triunfo a través de la determinación y el control. Mantén el rumbo hacia tu meta.", "Agua", "Cáncer", "Un guerrero con armadura en un carro tirado por dos esfinges, una negra y una blanca, bajo un dosel estrellado, con una ciudad al fondo."),
("La Fuerza", ["valentía","paciencia","compasión","control interior","confianza"], "Representa la fuerza interior, la paciencia y el dominio de uno mismo. La verdadera fuerza es la serenidad.", "Fuego", "Leo", "Una mujer con un vestido blanco que cierra suavemente las fauces de un león, con el símbolo del infinito sobre su cabeza y flores en el cabello."),
("El Ermitaño", ["introspección","soledad","sabiduría","búsqueda","guía interior"], "Invita a la reflexión y la búsqueda interior. Es tiempo de retirarse para encontrar respuestas.", "Tierra", "Virgo", "Un anciano barbado con una capa y un farol en la mano, caminando solo por una montaña nevada, apoyado en un bastón."),
("La Rueda de la Fortuna", ["destino","ciclos","cambio","suerte","movimiento"], "Simboliza los ciclos de la vida, el destino y los cambios inevitables. Todo está en movimiento.", "Fuego", "Júpiter", "Una gran rueda con letras y símbolos, rodeada por la esfinge en la cima, una serpiente descendiendo y Anubis ascendiendo; en las cuatro esquinas, sobre nubes, criaturas aladas leen libros."),
("La Justicia", ["equilibrio","verdad","justicia","causa y efecto","responsabilidad"], "Habla de equilibrio, honestidad y karma. Tus acciones tienen consecuencias; actúa con integridad.", "Aire", "Libra", "Una mujer sentada entre dos columnas, sosteniendo una espada en una mano y una balanza en la otra, con una corona y un velo."),
("El Colgado", ["pausa","entrega","nueva perspectiva","sacrificio","suspensión"], "Representa la pausa necesaria para ver las cosas desde otro ángulo. A veces hay que soltar para avanzar.", "Agua", "Neptuno", "Un hombre colgado boca abajo de un árbol por un pie, con la otra pierna cruzada, las manos a la espalda y un halo de luz alrededor de su cabeza."),
("La Muerte", ["transformación","final","renacimiento","cambio profundo","cierre"], "Simboliza el fin de una etapa y el renacimiento. Es una transformación profunda, no necesariamente literal.", "Agua", "Escorpio", "Un esqueleto con armadura negra montando un caballo blanco, portando una bandera con una rosa blanca, ante personas que yacen o suplican, con un sol naciente entre dos torres."),
("La Templanza", ["equilibrio","moderación","paciencia","armonía","sanación"], "Invita a la moderación, la paciencia y el equilibrio. Busca la armonía entre extremos.", "Fuego", "Sagitario", "Un ángel con alas que vierte agua de una copa a otra, con un pie en la tierra y otro en el agua, y un camino hacia las montañas al fondo."),
("El Diablo", ["tentación","apego","sombra","adicción","materialismo"], "Representa los apegos, las tentaciones y la sombra. Reconoce qué te ata para liberarte.", "Tierra", "Capricornio", "Una figura demoníaca con cuernos y alas de murciélago, sentada sobre un pedestal, con dos personas encadenadas a sus pies y una antorcha invertida."),
("La Torre", ["ruptura","revelación","caos","liberación","cambio súbito"], "Simboliza una ruptura repentina que derriba estructuras falsas. Después del caos viene la liberación.", "Fuego", "Marte", "Una torre alta golpeada por un rayo, con una corona que cae, llamas y dos personas precipitándose al vacío, bajo un cielo oscuro."),
("La Estrella", ["esperanza","inspiración","renovación","fe","serenidad"], "Habla de esperanza, inspiración y sanación. Después de la tormenta, llega la calma y la luz.", "Aire", "Acuario", "Una mujer desnuda arrodillada junto a un estanque, vertiendo agua de dos jarras, bajo un cielo con una estrella grande y siete estrellas pequeñas."),
("La Luna", ["ilusión","miedo","intuición","inconsciente","confusión"], "Representa lo oculto, los miedos y las ilusiones. Confía en tu intuición para atravesar la oscuridad.", "Agua", "Piscis", "Una luna creciente con rostro en el cielo, dos torres, un perro y un lobo aullando, y un cangrejo saliendo del agua."),
("El Sol", ["éxito","alegría","vitalidad","claridad","logro"], "Simboliza el éxito, la alegría y la claridad. Es un momento de plenitud y reconocimiento.", "Fuego", "Sol", "Un sol radiante con rostro, un niño desnudo montando un caballo blanco, con una bandera roja, y girasoles detrás de un muro."),
("El Juicio", ["renacimiento","despertar","evaluación","llamada","absolución"], "Invita a la reflexión y al despertar. Es momento de evaluar tu vida y responder a un llamado interior.", "Fuego", "Plutón", "Un ángel con trompeta en las nubes, personas resucitando de sus tumbas con los brazos levantados, y montañas al fondo."),
("El Mundo", ["culminación","logro","plenitud","viaje","integración"], "Representa la culminación de un ciclo y la plenitud. Has alcanzado la meta; celebra y prepárate para un nuevo comienzo.", "Tierra", "Saturno", "Una figura danzante dentro de una corona de laurel, sosteniendo dos bastones, rodeada por cuatro criaturas aladas en las esquinas."),
]

# ---------- ARCANOS MENORES: (nombre, palabras_clave, descripcion, ilustracion) en orden As,2..10,Sota,Caballero,Reina,Rey ----------
MENORES = {
"Bastos": ("Fuego", [
("As de Bastos", ["chispa","inicio","inspiración","potencial","acción"], "Una nueva chispa de creatividad o acción. El impulso inicial de un proyecto o pasión.", "Una mano que sale de una nube sosteniendo un bastón con brotes verdes, con un paisaje de colinas y un castillo al fondo."),
("Dos de Bastos", ["planificación","decisión","horizonte","elección","expansión"], "Momento de planificar y mirar hacia el futuro. Tienes el mundo en tus manos, pero debes elegir un camino.", "Un hombre sosteniendo un globo terráqueo en una mano y un bastón en la otra, mirando desde una muralla hacia el mar y las montañas."),
("Tres de Bastos", ["progreso","visión","expansión","espera","logro inicial"], "Los planes comienzan a tomar forma. Es un momento de mirar hacia adelante y expandir horizontes.", "Un hombre de espaldas mirando hacia el mar, con tres bastones clavados en la tierra, barcos navegando y montañas al fondo."),
("Cuatro de Bastos", ["celebración","hogar","estabilidad","logro","armonía"], "Celebración y estabilidad. Un logro importante o la consolidación de un hogar o proyecto.", "Cuatro bastones con una guirnalda de flores, dos personas celebrando con ramos de flores, y un castillo al fondo."),
("Cinco de Bastos", ["conflicto","competencia","desacuerdo","tensión","desafío"], "Conflicto o competencia. Varias personas o ideas compiten por la misma meta; es necesario encontrar un terreno común.", "Cinco jóvenes con bastones en alto, en una lucha o competencia, con un cielo claro y colinas al fondo."),
("Seis de Bastos", ["victoria","reconocimiento","éxito","orgullo","apoyo"], "Victoria y reconocimiento público. Tu esfuerzo es valorado y celebrado por los demás.", "Un jinete con una corona de laurel en un caballo blanco, sosteniendo un bastón con una guirnalda, rodeado de personas que lo aclaman."),
("Siete de Bastos", ["defensa","perseverancia","desafío","posición","coraje"], "Defensa de tu posición. Mantente firme y persevera ante la oposición o los desafíos.", "Un hombre en lo alto de una colina defendiéndose con un bastón contra otros seis bastones que se alzan hacia él."),
("Ocho de Bastos", ["velocidad","movimiento","noticias","acción rápida","progreso"], "Movimiento rápido y noticias. Las cosas se aceleran; es momento de actuar con rapidez.", "Ocho bastones volando por el aire en diagonal, con un paisaje de colinas y un río debajo."),
("Nueve de Bastos", ["resistencia","persistencia","defensa","experiencia","cautela"], "Resistencia y persistencia. Has llegado lejos; mantente en guardia pero confía en tu experiencia.", "Un hombre con la cabeza vendada sosteniendo un bastón, con ocho bastones detrás de él como una empalizada."),
("Diez de Bastos", ["carga","responsabilidad","agotamiento","deber","sobrecarga"], "Carga pesada y responsabilidad. Estás llevando demasiado; es momento de delegar o soltar.", "Un hombre cargando un haz de diez bastones con dificultad, caminando hacia una ciudad al fondo."),
("Sota de Bastos", ["entusiasmo","exploración","nuevas ideas","aprendizaje","curiosidad"], "Joven entusiasta con nuevas ideas. Representa el inicio de un proyecto o la curiosidad por aprender.", "Un joven de pie sosteniendo un bastón con brotes, con un sombrero con pluma, mirando hacia el horizonte desértico."),
("Caballero de Bastos", ["aventura","pasión","impulso","acción","viaje"], "Energía apasionada y aventurera. Actúa con impulso y entusiasmo, pero cuidado con la impulsividad.", "Un caballero con armadura y penacho rojo montando un caballo al galope, sosteniendo un bastón con brotes."),
("Reina de Bastos", ["confianza","independencia","liderazgo","creatividad","carisma"], "Mujer segura de sí misma y creativa. Representa el liderazgo con carisma y la expresión personal.", "Una mujer sentada en un trono con leones, sosteniendo un bastón y un girasol, con un gato negro a sus pies."),
("Rey de Bastos", ["visión","liderazgo","emprendimiento","autoridad","inspiración"], "Líder visionario y emprendedor. Representa la capacidad de inspirar y dirigir con una visión clara.", "Un rey sentado en un trono con leones y salamandras, sosteniendo un bastón con brotes, con una llama en la corona."),
]),
"Copas": ("Agua", [
("As de Copas", ["amor","sentimiento","nuevo comienzo emocional","intuición","compasión"], "Un nuevo comienzo emocional. Amor, compasión o una nueva conexión sentimental.", "Una mano que sale de una nube sosteniendo una copa de la que brotan cinco chorros de agua, con una paloma descendiendo y un lago con nenúfares."),
("Dos de Copas", ["unión","pareja","armonía","conexión","amor"], "Unión y conexión emocional. Representa una pareja, una amistad profunda o una alianza armoniosa.", "Un hombre y una mujer intercambiando copas, con un caduceo de dos serpientes y una cabeza de león alado entre ellos."),
("Tres de Copas", ["celebración","amistad","comunidad","alegría","compartir"], "Celebración y amistad. Es momento de compartir con amigos, comunidad o seres queridos.", "Tres mujeres danzando en círculo con copas en alto, con frutas y flores en el suelo y un cielo despejado."),
("Cuatro de Copas", ["apatía","contemplación","desinterés","insatisfacción","espera"], "Apatía o insatisfacción. Estás tan concentrado en lo que falta que no ves las oportunidades presentes.", "Un hombre sentado bajo un árbol con los brazos cruzados, tres copas en el suelo y una cuarta ofrecida por una mano desde una nube."),
("Cinco de Copas", ["pérdida","tristeza","duelo","arrepentimiento","esperanza"], "Pérdida y tristeza. Hay dolor por lo perdido, pero aún quedan copas en pie; mira lo que queda.", "Una figura con capa negra mirando tres copas caídas, con dos copas en pie detrás de ella y un puente sobre un río al fondo."),
("Seis de Copas", ["nostalgia","infancia","recuerdos","inocencia","regreso"], "Nostalgia y recuerdos. Representa la infancia, el pasado o el regreso a un lugar o estado emocional familiar.", "Dos niños en un jardín, uno ofreciendo una copa con flores a otro, con copas llenas de flores y una casa al fondo."),
("Siete de Copas", ["ilusión","fantasía","opciones","confusión","sueños"], "Ilusiones y opciones. Hay muchas posibilidades, pero no todas son realistas; distingue entre sueño y realidad.", "Un hombre mirando siete copas flotando en las nubes, cada una con un símbolo diferente (castillo, joyas, corona, dragón, etc.)."),
("Ocho de Copas", ["partida","búsqueda","abandono","desilusión","crecimiento"], "Partida en busca de algo más. Abandonas una situación emocional que ya no te satisface para buscar un sentido más profundo.", "Una figura con capa y bastón caminando hacia las montañas, dejando atrás ocho copas apiladas, bajo una luna con rostro que eclipsa al sol."),
("Nueve de Copas", ["satisfacción","deseo cumplido","bienestar","alegría","gratitud"], "Satisfacción y deseos cumplidos. Es una carta de bienestar emocional y gratitud.", "Un hombre sentado con los brazos cruzados y expresión satisfecha, con nueve copas dispuestas en un arco detrás de él."),
("Diez de Copas", ["felicidad familiar","armonía","plenitud emocional","hogar","amor"], "Felicidad familiar y plenitud emocional. Representa la armonía en el hogar y las relaciones.", "Una pareja con los brazos levantados hacia un arco iris con diez copas, con dos niños danzando y una casa al fondo."),
("Sota de Copas", ["sensibilidad","creatividad","mensaje emocional","intuición","juventud"], "Joven sensible y creativo. Representa un mensaje emocional, una nueva inspiración artística o una persona joven e intuitiva.", "Un joven con ropa elegante sosteniendo una copa de la que sale un pez, mirando hacia el mar."),
("Caballero de Copas", ["romance","idealismo","imaginación","galanteo","ensueño"], "Caballero romántico e idealista. Representa el galanteo, la búsqueda de un ideal amoroso o la imaginación creativa.", "Un caballero con armadura montando un caballo blanco, sosteniendo una copa, con un río y colinas al fondo."),
("Reina de Copas", ["empatía","compasión","intuición","cuidado","sabiduría emocional"], "Mujer empática y compasiva. Representa la sabiduría emocional, la intuición y el cuidado de los demás.", "Una mujer sentada en un trono junto al mar, sosteniendo una copa cerrada y mirando hacia ella, con conchas y piedras a sus pies."),
("Rey de Copas", ["control emocional","sabiduría","equilibrio","compasión","autoridad serena"], "Hombre sabio y emocionalmente equilibrado. Representa el dominio de las emociones y la capacidad de guiar con compasión.", "Un rey sentado en un trono flotando sobre el mar, sosteniendo una copa y un cetro, con un pez saltando y barcos al fondo."),
]),
"Espadas": ("Aire", [
("As de Espadas", ["claridad","verdad","decisión","intelecto","corte"], "Claridad mental y verdad. Un momento de decisión firme o de comprender algo con nitidez.", "Una mano que sale de una nube sosteniendo una espada erguida, con una corona de laurel y una rama de palma, y montañas al fondo."),
("Dos de Espadas", ["indecisión","equilibrio","bloqueo","paz mental","elección"], "Indecisión o bloqueo mental. Estás en una encrucijada y necesitas encontrar el equilibrio para decidir.", "Una mujer con los ojos vendados sosteniendo dos espadas cruzadas, sentada en un banco de piedra, con el mar y una luna creciente al fondo."),
("Tres de Espadas", ["dolor","corazón roto","tristeza","traición","duelo"], "Dolor y tristeza. Representa un corazón roto, una traición o una verdad dolorosa.", "Un corazón rojo atravesado por tres espadas, bajo nubes grises y lluvia."),
("Cuatro de Espadas", ["descanso","recuperación","pausa","meditación","retiro"], "Descanso y recuperación. Es momento de retirarse, descansar y recuperar fuerzas mentales.", "Un caballero yacente sobre una tumba, con tres espadas colgadas en la pared y una cuarta bajo la tumba, y un vitral al fondo."),
("Cinco de Espadas", ["conflicto","derrota","orgullo","victoria vacía","traición"], "Conflicto y derrota. Una victoria que no vale la pena o una situación de conflicto donde todos pierden.", "Un hombre sonriente sosteniendo tres espadas, mientras dos figuras se alejan derrotadas hacia el mar, con dos espadas en el suelo."),
("Seis de Espadas", ["transición","viaje","cambio","superación","alejamiento"], "Transición y cambio. Dejas atrás una situación difícil para ir hacia aguas más calmadas.", "Una barca con un barquero, una mujer y un niño cruzando un río, con seis espadas clavadas en la barca y una orilla al fondo."),
("Siete de Espadas", ["engaño","astucia","robo","estrategia","traición"], "Engaño o astucia. Alguien actúa con sigilo o engaño; también puede indicar una estrategia poco honesta.", "Un hombre escapando sigilosamente con cinco espadas en los brazos, dejando dos espadas clavadas en el suelo, con un campamento al fondo."),
("Ocho de Espadas", ["bloqueo","restricción","impotencia","miedo","autoengaño"], "Bloqueo y restricción. Te sientes atrapado, pero las ataduras son más mentales que reales.", "Una mujer con los ojos vendados y atada, rodeada por ocho espadas clavadas en el suelo, con un castillo en la colina al fondo."),
("Nueve de Espadas", ["ansiedad","pesadillas","angustia","preocupación","insomnio"], "Ansiedad y angustia. Preocupaciones que no te dejan dormir; los miedos parecen más grandes de lo que son.", "Una persona sentada en la cama con la cabeza entre las manos, con nueve espadas colgadas en la pared oscura."),
("Diez de Espadas", ["final","derrota","agotamiento","liberación","tocar fondo"], "Final doloroso. Una situación ha llegado a su fin; tocar fondo permite empezar a reconstruir.", "Una figura yacente atravesada por diez espadas en la espalda, con un cielo oscuro y un sol naciente en el horizonte."),
("Sota de Espadas", ["curiosidad","vigilancia","aprendizaje","comunicación","mente aguda"], "Joven curioso y vigilante. Representa la búsqueda de la verdad, el aprendizaje intelectual o una comunicación directa.", "Un joven de pie sosteniendo una espada en alto, con el cabello al viento, mirando hacia el horizonte con nubes."),
("Caballero de Espadas", ["acción","impulso","determinación","conflicto","velocidad"], "Caballero decidido y veloz. Actúa con determinación, pero puede ser impulsivo o agresivo en el conflicto.", "Un caballero con armadura montando un caballo al galope, sosteniendo una espada en alto, con árboles inclinados por el viento."),
("Reina de Espadas", ["inteligencia","objetividad","claridad","independencia","franqueza"], "Mujer inteligente y objetiva. Representa la claridad mental, la franqueza y la capacidad de ver las cosas con nitidez.", "Una mujer sentada en un trono con mariposas y nubes, sosteniendo una espada erguida y extendiendo la otra mano, con un pájaro al fondo."),
("Rey de Espadas", ["autoridad intelectual","lógica","verdad","justicia","decisión"], "Hombre de autoridad intelectual. Representa la lógica, la verdad y la capacidad de tomar decisiones justas y firmes.", "Un rey sentado en un trono con mariposas y nubes, sosteniendo una espada erguida, con dos pájaros volando al fondo."),
]),
"Oros": ("Tierra", [
("As de Oros", ["oportunidad material","semilla","prosperidad","inicio concreto","abundancia"], "Nueva oportunidad material. Una semilla de prosperidad, un proyecto concreto o un nuevo comienzo en lo económico.", "Una mano que sale de una nube sosteniendo una moneda de oro con una estrella, con un jardín florido y un arco al fondo."),
("Dos de Oros", ["equilibrio","adaptación","malabares","prioridades","flexibilidad"], "Equilibrio y adaptación. Estás haciendo malabares con dos situaciones; necesitas mantener el equilibrio y priorizar.", "Un hombre haciendo malabares con dos monedas de oro unidas por una cinta en forma de ocho, con barcos navegando entre olas al fondo."),
("Tres de Oros", ["trabajo en equipo","colaboración","habilidad","aprendizaje","construcción"], "Trabajo en equipo y colaboración. Tus habilidades son reconocidas; es momento de construir con otros.", "Un cantero trabajando en una catedral, con un monje y un arquitecto que le muestran los planos, y tres monedas de oro en el arco."),
("Cuatro de Oros", ["estabilidad","control","posesión","seguridad","avaricia"], "Estabilidad y control material. Puede indicar seguridad financiera o, en exceso, apego y avaricia.", "Un hombre sentado abrazando una moneda de oro, con otra bajo sus pies y dos sobre su corona, y una ciudad al fondo."),
("Cinco de Oros", ["dificultad","pérdida material","inseguridad","escasez","exclusión"], "Dificultad económica o sensación de escasez. Puede indicar preocupación por el dinero o sentirse excluido.", "Dos mendigos caminando descalzos por la nieve, uno con muletas, bajo un vitral con cinco monedas de oro."),
("Seis de Oros", ["generosidad","caridad","intercambio","ayuda","equilibrio material"], "Generosidad y ayuda. Representa el intercambio justo, la caridad o la recepción de apoyo material.", "Un hombre rico dando monedas a dos mendigos arrodillados, con una balanza en la otra mano y seis monedas de oro."),
("Siete de Oros", ["paciencia","evaluación","inversión","espera","cultivo"], "Paciencia y evaluación. Has sembrado y ahora debes esperar; es momento de revisar tu inversión y confiar en el proceso.", "Un hombre apoyado en una azada mirando un arbusto con siete monedas de oro, con un paisaje de cultivo."),
("Ocho de Oros", ["trabajo","oficio","dedicación","aprendizaje","esfuerzo"], "Trabajo y dedicación. Representa el esfuerzo constante, el aprendizaje de un oficio o la mejora de una habilidad.", "Un artesano trabajando en una moneda de oro sobre un banco, con las demás monedas ya terminadas expuestas a su alrededor y una ciudad al fondo."),
("Nueve de Oros", ["independencia","logro material","autosuficiencia","disfrute","seguridad"], "Independencia y logro material. Disfrutas de los frutos de tu esfuerzo y de una situación de autosuficiencia.", "Una mujer con un vestido elegante de pie en un jardín, con un halcón en la mano, rodeada de nueve monedas de oro y vides."),
("Diez de Oros", ["riqueza","herencia","estabilidad familiar","éxito material","legado"], "Riqueza y estabilidad familiar. Representa el éxito material, la herencia o la consolidación de un patrimonio.", "Una familia (anciano, pareja y niño) bajo un arco, con diez monedas de oro dispuestas como un árbol genealógico, y perros y un castillo al fondo."),
("Sota de Oros", ["estudio","aplicación","nuevo proyecto","materialización","aprendiz"], "Joven aplicado en el estudio o el trabajo. Representa el inicio de un proyecto concreto o el aprendizaje de una habilidad práctica.", "Un joven de pie sosteniendo una moneda de oro con ambas manos, mirándola con atención, con un campo y montañas al fondo."),
("Caballero de Oros", ["paciencia","método","constancia","trabajo","fiabilidad"], "Caballero paciente y metódico. Actúa con constancia y fiabilidad, aunque a veces puede ser demasiado lento o rutinario.", "Un caballero con armadura montando un caballo negro parado, sosteniendo una moneda de oro, con un campo arado al fondo."),
("Reina de Oros", ["practicidad","seguridad","cuidado material","independencia","abundancia"], "Mujer práctica y segura. Representa la capacidad de cuidar y administrar los recursos materiales con sabiduría.", "Una mujer sentada en un trono con cabras y rosas, sosteniendo una moneda de oro en el regazo, con un jardín y un conejo a sus pies."),
("Rey de Oros", ["éxito material","autoridad","estabilidad","riqueza","emprendimiento"], "Hombre de éxito material y autoridad. Representa la estabilidad financiera, el emprendimiento sólido y la capacidad de gestionar recursos.", "Un rey sentado en un trono con cabezas de toro, sosteniendo una moneda de oro y un cetro, con un castillo y viñedos al fondo."),
]),
}

# ---------- PROYECTO BEBÉ: símbolos y frases de los Mayores (es, en, frase para leer en voz alta) ----------
BEBE_MAYOR = {
0:  ("un personaje redondo, pequeño y negro sólido, con una cara muy simple (dos puntos blancos como ojos, una sonrisa curva blanca) y dos piernas cortas y gruesas, dando un paso hacia adelante a la derecha, de pie sobre una repisa negra horizontal y gruesa", "a small solid black round character with a very simple smiling face (two white dot eyes, one curved white smile) and two short thick legs, taking one step forward to the right, standing on a thick black horizontal ledge", "El Loco: cada día, un paso nuevo."),
1:  ("una mano abierta grande, negra y sólida, con la palma hacia arriba y forma muy simple tipo manopla, y flotando sobre la palma una estrella de cinco puntas, negra y sólida, con las puntas redondeadas y una cara muy simple (dos puntos blancos como ojos, una sonrisa curva blanca)", "one large solid black open hand, palm up, in a very simple mitten-like shape, with a solid black five-pointed star with rounded tips floating above the palm, the star has a very simple smiling face (two white dot eyes, one curved white smile)", "El Mago: tienes todo lo que necesitas."),
2:  ("dos columnas altas y gruesas, una a la izquierda (negra sólida) y otra a la derecha (blanca con contorno negro grueso), y entre ellas una luna creciente grande, negra y sólida, con las puntas hacia arriba como una cuna", "two tall thick pillars, the left one solid black and the right one white with a thick black outline, and between them one large solid black crescent moon with its horns pointing upward like a cradle", "La Sacerdotisa: escuchamos en silencio, contigo."),
3:  ("un corazón grande, negro y sólido, con una cara muy simple (dos puntos blancos como ojos, una sonrisa curva blanca), y una corona simple, negra y sólida, con tres puntas redondeadas apoyada sobre el corazón y separada de él por un pequeño hueco blanco, sin aro alrededor", "one large solid black heart with a very simple smiling face (two white dot eyes, one curved white smile), and a simple solid black crown with three rounded points sitting on top of the heart, separated from it by a thin white gap, no ring around it", "La Emperatriz: el cuidado y el amor que te rodean."),
4:  ("un cuadrado grande de esquinas redondeadas, negro y sólido, con una cara muy simple (dos puntos blancos como ojos, una sonrisa curva blanca), y sobre él una corona simple de tres puntas redondeadas dibujada solo con un contorno negro grueso y el interior blanco, separada del cuadrado por un pequeño hueco blanco", "one large solid black rounded square with a very simple smiling face (two white dot eyes, one curved white smile), and sitting on top of it a simple crown with three rounded points drawn as a thick black outline with a white inside (not filled), separated from the square by a thin white gap", "El Emperador: aquí estás segura."),
5:  ("una llave grande, negra y sólida, en posición vertical: arriba una argolla redonda grande con una cara muy simple (dos puntos blancos como ojos, una sonrisa curva blanca), debajo un vástago recto y grueso con los extremos redondeados y dos dientes cortos, gruesos y cuadrados de esquinas redondeadas que salen hacia la derecha", "one large solid black key standing upright: at the top a large round bow with a very simple smiling face (two white dot eyes, one curved white smile), below it a thick straight shaft with rounded ends and two short thick square teeth with rounded corners sticking out to the right", "El Hierofante: aprenderás mucho, paso a paso."),
6:  ("un corazón mediano negro sólido (sin cara) centrado arriba y debajo dos círculos grandes uno al lado del otro, casi tocándose, cada uno con una cara muy simple y sonriente: el izquierdo negro sólido con la cara blanca y el derecho blanco con contorno negro grueso y la cara negra", "one medium solid black heart (no face) centered at the top and below it two large circles side by side, almost touching, each with a very simple smiling face: the left one solid black with a white face and the right one white with a thick black outline and a black face", "Los Enamorados: naciste del amor."),
7:  ("un carrito de juguete muy simple visto de lado: la caja es un rectángulo grande de esquinas redondeadas, negro y sólido, con una cara muy simple (dos puntos blancos como ojos, una sonrisa curva blanca), y debajo dos ruedas grandes e idénticas, cada una un círculo con contorno negro grueso, interior blanco y un punto negro sólido en el centro, sin rayos, solapadas con las esquinas inferiores de la caja y separadas de ella por un pequeño hueco blanco", "a very simple toy cart seen from the side: the body is one large solid black rounded rectangle with a very simple smiling face (two white dot eyes, one curved white smile), and under it two large identical wheels, each a perfect circle with a thick black outline, white inside and a solid black round dot in the center, no spokes, overlapping the lower corners of the body and separated from it by a thin white gap", "El Carro: avanzamos juntos."),
8:  ("una cara de león muy simple y amistosa, de frente: un círculo grande negro sólido con dos orejas pequeñas redondas, dos puntos blancos como ojos, una pequeña nariz blanca en triángulo redondeado y una sonrisa curva blanca, rodeado de una melena de contorno negro grueso formada por 10 festones redondeados como pétalos, blanca por dentro", "a very simple friendly lion face, front view: a large solid black circle with two small round ears, two white dot eyes, a small white rounded triangle nose and one curved white smile, surrounded by a mane drawn as a thick black outline of 10 large rounded petal-like scallops, white inside", "La Fuerza: tu fuerza es suave y valiente."),
9:  ("una linterna grande y simple, en vertical: asa arqueada negra gruesa arriba, tapa redondeada negra sólida, cuerpo de rectángulo redondeado negro sólido con una ventana blanca grande y redondeada, y base redondeada negra sólida; dentro de la ventana una llama negra sólida en forma de gota redondeada con una cara muy simple (dos puntos blancos como ojos, una sonrisa curva blanca)", "one large simple lantern, upright: a thick black arched handle on top, a solid black rounded cap, a solid black rounded rectangle body with one large white rounded window and a solid black rounded base; inside the window one solid black flame (a rounded teardrop) with a very simple smiling face (two white dot eyes, one curved white smile)", "El Ermitaño: una lucecita que te acompaña."),
10: ("una rueda negra grande: un anillo circular grueso perfectamente redondo con 6 rayos negros sólidos (uno arriba, uno abajo y cuatro en diagonal) y un buje central redondo, negro y grande, con una cara muy simple (dos puntos blancos como ojos, una sonrisa curva blanca)", "a large thick black wheel: a perfectly round thick ring with 6 solid black spokes (one up, one down and four diagonal) and a large solid black round hub in the center with a very simple smiling face (two white dot eyes, one curved white smile)", "La Rueda de la Fortuna: todo gira, y siempre estamos contigo."),
11: ("una balanza simétrica con dos platos redondos", "a symmetrical scale with two round pans", "La Justicia: todo en equilibrio."),
12: ("una figura simple y sonriente de cabeza para abajo", "a simple smiling figure upside down", "El Colgado: a veces todo se ve distinto, ¡y es divertido!"),
13: ("una mariposa grande de alas simétricas", "a large butterfly with symmetrical wings", "La Muerte: la mariposa que cambia y crece, como tú."),
14: ("dos copas grandes con un arco de agua entre ellas", "two large cups with an arc of water between them", "La Templanza: con calma y con cariño."),
15: ("una cadena grande de tres eslabones, abiertos y sueltos", "a large chain of three open, loose links", "El Diablo: lo que nos ata se puede soltar."),
16: ("una torre alta con un rayo en zigzag", "a tall tower with a zigzag lightning bolt", "La Torre: aunque truene, estamos contigo."),
17: ("una estrella grande de ocho puntas, negra y sólida, con una cara muy simple (dos puntos blancos como ojos, una sonrisa curva blanca), rodeada de siete puntos negros redondos y gruesos dispuestos en arco", "a large solid black eight-pointed star with a very simple smiling face (two white dot eyes, one curved white smile), surrounded by seven thick solid black round dots arranged in an arc", "La Estrella: eres nuestra luz."),
18: ("una luna llena grande: un círculo negro sólido y grueso con una cara dormida muy simple (dos líneas curvas blancas y gruesas como ojos cerrados, una sonrisa pequeña, curva y blanca) y una media luna blanca recortada en el lado derecho", "a large full moon, a thick solid black circle with a very simple sleeping face (two thick white curved lines as closed eyes, one small curved white smile) and a thick white crescent moon shape cut out on the right side", "La Luna: la luna te cuida mientras duermes."),
19: ("un sol grande: un círculo negro sólido y grueso con una cara muy simple (dos puntos blancos como ojos, una sonrisa curva blanca), rodeado de 8 puntas triangulares negras, gruesas y simétricas", "a large sun, a thick solid black circle with a very simple face (two white dot eyes, one curved white smile), surrounded by 8 thick solid black triangular points, symmetrical", "El Sol: la alegría de que estés aquí."),
20: ("un cuerno grande con ondas de sonido", "a large horn with sound waves", "El Juicio: ¡despierta, hola mundo!"),
21: ("un anillo circular negro, grande y grueso (hueco, blanco por dentro), con un corazón negro sólido y grande en el centro, con una cara muy simple (dos puntos blancos como ojos, una sonrisa curva blanca)", "a large thick black circle ring (hollow, white inside) with one large solid black heart in its center, the heart has a very simple smiling face (two white dot eyes, one curved white smile)", "El Mundo: todo un mundo te espera, y aquí estamos."),
}
# Orden en que se muestran los Mayores (primero los de mayor contraste y más simples; Diablo y Torre al final)
ORDEN_MAYORES = [19, 18, 17, 21, 10, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 20, 15, 16]

# ---------- Menores: objetos, colores, números y figuras para el set de color ----------
PALO = {
 "Bastos":  dict(art="un", s_es="bastón grueso con una hojita", p_es="bastones gruesos con una hojita", s_en="thick wand with one small leaf", p_en="thick wands with one small leaf each",
                 fill_es="relleno plano rojo", fill_en="flat solid red fill", colores=["rojo","negro","blanco"], adj="rojo", frase="con energía"),
 "Copas":   dict(art="una", s_es="copa grande", p_es="copas grandes", s_en="large cup", p_en="large cups",
                 fill_es="relleno plano amarillo", fill_en="flat solid yellow fill", colores=["amarillo","negro","blanco"], adj="amarillo", frase="con cariño"),
 "Espadas": dict(art="una", s_es="espada gruesa de punta redondeada", p_es="espadas gruesas de punta redondeada", s_en="thick sword with a rounded tip", p_en="thick swords with rounded tips",
                 fill_es="solo negro y blanco, sin otros colores", fill_en="black and white only, no other colors", colores=["negro","blanco"], adj="negro", frase="con claridad"),
 "Oros":    dict(art="una", s_es="moneda grande con una estrella", p_es="monedas grandes con una estrella", s_en="large coin with a star", p_en="large coins each with a star",
                 fill_es="relleno plano amarillo con la estrella negra", fill_en="flat solid yellow fill with a black star", colores=["amarillo","negro","blanco"], adj="amarillo", frase="con abundancia"),
}
NUM_ES = {2:"dos",3:"tres",4:"cuatro",5:"cinco",6:"seis",7:"siete",8:"ocho",9:"nueve",10:"diez"}
NUM_EN = {2:"two",3:"three",4:"four",5:"five",6:"six",7:"seven",8:"eight",9:"nine",10:"ten"}
FRASE_NUM = {1:"el primero, un comienzo",2:"dos, siempre juntos",3:"tres, creciendo",4:"cuatro, seguros en casa",5:"cinco, manos abiertas",
             6:"seis, compartimos",7:"siete, con calma y paciencia",8:"ocho, en movimiento",9:"nueve, casi llegamos",10:"diez, todo completo"}
FIGURA = {
 "Sota":      ("una carita redonda con sombrero de pluma", "a round smiling face with a feathered hat", "pequeña curiosa"),
 "Caballero": ("una cabeza de caballo sencilla", "a simple horse head", "valiente explorador"),
 "Reina":     ("una corona pequeña con un corazón", "a small crown with a heart", "cuidar con ternura"),
 "Rey":       ("una corona grande de tres picos", "a large three-pointed crown", "proteger con calma"),
}
# Secuencia de color (20 cartas): los 4 Ases, luego Tres, Seis, Diez y Reina de cada palo
PALOS_ORD = ["Bastos", "Copas", "Espadas", "Oros"]
SEC_MENORES = [(p, v) for v in ["As", "3", "6", "10", "Reina"] for p in PALOS_ORD]

def simbolo_menor(palo, valor):
    P = PALO[palo]
    if valor in FIGURA:
        fe, fn, _ = FIGURA[valor]
        return (f"{fe}, junto a {P['art']} {P['s_es']}", f"{fn}, next to one {P['s_en']}")
    n = 1 if valor == "As" else int(valor)
    if n == 1:
        return (f"{P['art']} {P['s_es']}", f"one {P['s_en']}")
    extra_es = ", en dos filas ordenadas" if n >= 7 else (", bien separados" if palo == "Bastos" else ", bien separadas")
    extra_en = ", in two neat rows" if n >= 7 else ", well spaced"
    return (f"{NUM_ES[n]} {P['p_es']}{extra_es}", f"{NUM_EN[n]} {P['p_en']}{extra_en}")

def frase_menor(nombre, palo, valor):
    P = PALO[palo]
    if valor in FIGURA:
        return f"{nombre}: {FIGURA[valor][2]}, {P['frase']}."
    n = 1 if valor == "As" else int(valor)
    return f"{nombre}: {FRASE_NUM[n]}, {P['frase']}."

BANDAS_ES = ("Tarjeta de tarot vertical 2:3 para bebé, fondo blanco puro, marco negro grueso con esquinas redondeadas. "
             "Deja una franja blanca vacía arriba y otra abajo, de cerca del 12 % de la altura cada una y ambas exactamente del mismo alto, sin texto, "
             "cada una separada del área central por una línea negra gruesa. ")
BANDAS_EN = ("Vertical 2:3 tarot card for a baby, pure white background, thick black rounded frame. "
             "Leave an empty white band at the top and another at the bottom, each about 12% of the card height and both exactly the same height, with no text, "
             "each separated from the central area by a thick black horizontal line. ")
CIERRE_ES = "Formas planas, líneas gruesas y uniformes, máximo contraste, minimalista. Sin pestañas, sin líneas finas, sin sombras, sin degradados, sin texto, sin números."
CIERRE_EN = "Flat shapes, thick uniform lines, maximum contrast, minimalist. No eyelashes, no thin lines, no shadows, no gradients, no text, no numbers."

def prompt_bw(s_es, s_en):
    es = BANDAS_ES + f"Al centro: {s_es}. " + CIERRE_ES
    en = BANDAS_EN + f"Center: {s_en}. " + CIERRE_EN
    return es, en

def prompt_color(s_es, s_en, fill_es, fill_en):
    es = BANDAS_ES + f"Al centro: {s_es}, {fill_es}. " + CIERRE_ES
    en = BANDAS_EN + f"Center: {s_en}, {fill_en}. " + CIERRE_EN
    return es, en

ROMANOS = ["0","I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV","XVI","XVII","XVIII","XIX","XX","XXI"]
ROM_MENOR = {"As":"I","2":"II","3":"III","4":"IV","5":"V","6":"VI","7":"VII","8":"VIII","9":"IX","10":"X","Sota":"XI","Caballero":"XII","Reina":"XIII","Rey":"XIV"}

def semana(dia): return (dia - 1) // 7 + 1

def REG_VACIO():
    return dict(estado="pendiente", archivo_original=None, archivo_final=None, generador=None, modelo=None, seed=None,
                id_generacion=None, resolucion=None, formato=None, version=None, fecha_generacion=None, prompt_usado=None, notas=None)

cartas = []
# Mayores
for i, (nom, keys, desc, elem, astro, ilu) in enumerate(MAYORES):
    s_es, s_en, frase = BEBE_MAYOR[i]
    pes, pen = prompt_bw(s_es, s_en)
    pos = ORDEN_MAYORES.index(i)
    dia = 1 + 2 * pos
    cartas.append(dict(id=i, valor=str(i), nombre=nom, arcano="Mayor", palabras_clave=keys, descripcion=desc, elemento=elem,
        correspondencia_astrologica=astro, ilustracion=ilu,
        etiqueta=dict(superior=ROMANOS[i], inferior=nom.upper()), registro=REG_VACIO(),
        bebe=dict(orden=pos + 1, fase="blanco_negro", semana=semana(dia), dia_inicio=dia, colores=["negro","blanco"],
                  simbolo=s_es, simbolo_en=s_en, frase_padres=frase, prompt_es=pes, prompt_en=pen)))
# Menores
nid = 22
VALORES = ["As","2","3","4","5","6","7","8","9","10","Sota","Caballero","Reina","Rey"]
for palo in PALOS_ORD:
    elem, lista = MENORES[palo]
    for j, (nom, keys, desc, ilu) in enumerate(lista):
        valor = VALORES[j]
        P = PALO[palo]
        s_es, s_en = simbolo_menor(palo, valor)
        pes, pen = prompt_color(s_es, s_en, P["fill_es"], P["fill_en"])
        if (palo, valor) in SEC_MENORES:
            k = SEC_MENORES.index((palo, valor))
            dia = 45 + (k * 47) // 20
            orden, fase, sem, dini = 22 + k + 1, "color", semana(dia), dia
        else:
            orden, fase, sem, dini = None, "color_extra", None, None
        cartas.append(dict(id=nid, valor=valor, nombre=nom, arcano="Menor", palo=palo, palabras_clave=keys, descripcion=desc, elemento=elem, ilustracion=ilu,
            etiqueta=dict(superior=ROM_MENOR[valor], inferior=nom.upper()), registro=REG_VACIO(),
            bebe=dict(orden=orden, fase=fase, semana=sem, dia_inicio=dini, colores=P["colores"],
                      simbolo=s_es, simbolo_en=s_en, frase_padres=frase_menor(nom, palo, valor), prompt_es=pes, prompt_en=pen)))
        nid += 1

# Registro de El Sol (primera imagen generada)
sol = cartas[19]
sol["registro"] = dict(estado="generada", archivo_original="originales/01_19_el-sol_v1.png", archivo_final="finales/01_19_el-sol_v1.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1024x1536", formato="PNG", version="v1",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de la carta El Sol (franjas vacías arriba y abajo, sin texto); etiqueta añadida después en lote.",
    notas="Sin metadatos recuperables del generador. El identificador de generación no es la seed. Primera imagen del mazo, usada como referencia de estilo.")

luna = cartas[18]
luna["registro"] = dict(estado="generada", archivo_original="originales/02_18_la-luna_v2.png", archivo_final="finales/02_18_la-luna_v2.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1024x1536", formato="PNG", version="v2",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de La Luna con cara dormida y media luna blanca recortada en el lado derecho; etiqueta añadida después con herramientas/etiquetar.py.",
    notas="v1 (círculo negro con cara dormida, sin media luna) descartada por parecer un emoji; v2 añade la media luna recortada. Original recuperado del PDF exportado desde Canva (1024x1536 px). Franja superior más baja que la inferior (112 px frente a 167 px), igual que en el resto del mazo.")

estr = cartas[17]
estr["registro"] = dict(estado="generada", archivo_original="originales/03_17_la-estrella_v1.png", archivo_final="finales/03_17_la-estrella_v1.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1024x1536", formato="PNG", version="v1",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de La Estrella con la variante de cara sonriente en la estrella; etiqueta añadida después con herramientas/etiquetar.py.",
    notas="Original recuperado del PDF exportado desde Canva (1024x1536 px); sustituye a una captura de pantalla usada al principio. Franjas de distinto alto (superior más baja) pese a pedir 'exactly the same height'.")

mundo = cartas[21]
mundo["registro"] = dict(estado="generada", archivo_original="originales/04_21_el-mundo_v1.png", archivo_final="finales/04_21_el-mundo_v1.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1024x1536", formato="PNG", version="v1",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de El Mundo (anillo hueco con corazón central) con la variante de cara sonriente en el corazón; etiqueta añadida después con herramientas/etiquetar.py.",
    notas="Original recuperado del PDF exportado desde Canva (1024x1536 px). Franja superior más baja que la inferior, igual que el resto del mazo.")

rueda = cartas[10]
rueda["registro"] = dict(estado="generada", archivo_original="originales/05_10_la-rueda-de-la-fortuna_v3.png", archivo_final="finales/05_10_la-rueda-de-la-fortuna_v3.png",
    generador="Dibujo con código (Python/Pillow), herramientas/dibujar_rueda.py", modelo="No aplica (no es una imagen de IA)", seed=None, id_generacion=None, resolucion="1024x1536", formato="PNG", version="v3",
    fecha_generacion="2026-12-18", prompt_usado="No aplica: dibujada con código sobre el marco y las franjas de El Mundo; 6 rayos, anillo perfectamente circular y buje grande con cara.",
    notas="v1 (generador, 8 rayos, anillo irregular) y v2 (generador, 6 rayos, marco recortado en los bordes) descartadas; v2 está en descartadas/. La v3 se dibujó con código para tener círculos exactos y el mismo marco que el resto del mazo. Etiqueta en dos líneas (LA RUEDA DE / LA FORTUNA).")

loco = cartas[0]
loco["registro"] = dict(estado="generada", archivo_original="originales/06_00_el-loco_v1.png", archivo_final="finales/06_00_el-loco_v1.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1024x1536", formato="PNG", version="v1",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de El Loco: personaje redondo con cara y piernas, dando un paso sobre una repisa; etiqueta añadida después con herramientas/etiquetar.py.",
    notas="Original recuperado del PDF exportado desde Canva. Se representa sin el sol ni el perro de la carta clásica para no repetir El Sol. La repisa es una barra horizontal sin borde marcado.")

mago = cartas[1]
mago["registro"] = dict(estado="generada", archivo_original="originales/07_01_el-mago_v3.png", archivo_final="finales/07_01_el-mago_v3.png",
    generador="Mixto: estrella, marco y franjas del generador (v2); mano dibujada con código (herramientas/dibujar_mano_mago.py)", modelo="No verificado (estrella); no aplica (mano)", seed=None,
    id_generacion=None, resolucion="1024x1536", formato="PNG", version="v3",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de El Mago (v1 y v2 con el generador); en la v3 la mano se sustituyó por una dibujada con código y la estrella se conservó de la v2.",
    notas="v1 (generador, declarado OpenAI ImageGen, id 9ca64955-b113-42a4-b07f-c0c6845cd513): mano orgánica, poco legible. v2 (generador, sin metadatos): mano de 4 dedos pero con ranuras finas. v3: mano geométrica (4 dedos iguales y pulgar) dibujada con código bajo la estrella de la v2. La estrella es de 5 puntas para no confundirla con La Estrella (8).")

sac = cartas[2]
sac["registro"] = dict(estado="generada", archivo_original="originales/08_02_la-sacerdotisa_v2.png", archivo_final="finales/08_02_la-sacerdotisa_v2.png",
    generador="Dibujo con código (Python/Pillow), herramientas/dibujar_sacerdotisa.py", modelo="No aplica (no es una imagen de IA)", seed=None, id_generacion=None, resolucion="1024x1536", formato="PNG", version="v2",
    fecha_generacion="2026-12-18", prompt_usado="No aplica: dibujada con código sobre el marco y las franjas estándar del mazo (las de El Mundo); columnas de 130 px (una negra, otra blanca con contorno de 36 px) y luna creciente en cuna con puntas redondeadas.",
    notas="v1 (generador, sin metadatos): columnas anchas casi pegadas al marco, puntas de la luna afiladas y franjas distintas al resto del mazo; se conserva el original en originales/. La v2 usa el marco estándar, figura al 71 % del ancho y simetría exacta.")

emp = cartas[3]
emp["registro"] = dict(estado="generada", archivo_original="originales/09_03_la-emperatriz_v1.png", archivo_final="finales/09_03_la-emperatriz_v1.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1024x1536", formato="PNG", version="v1",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de La Emperatriz: corazón con cara y corona de tres puntas redondeadas encima, sin aro; etiqueta añadida después con herramientas/etiquetar.py.",
    notas="Aprobada sin cambios a la primera. Figura al 74 % del ancho y centrada (centro en x = 511.5 de 1024). Marco con franjas 108/174 px, similar a El Mago.")

empr = cartas[4]
empr["registro"] = dict(estado="generada", archivo_original="originales/10_04_el-emperador_v1.png", archivo_final="finales/10_04_el-emperador_v1.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1024x1536", formato="PNG", version="v1",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de El Emperador: cuadrado redondeado sólido con cara y corona hueca (solo contorno) encima; etiqueta añadida después con herramientas/etiquetar.py.",
    notas="Aprobada a la primera. La figura ocupa solo el 64 % del ancho (el objetivo era 75 %) y el contorno de la corona mide unos 29 px, más fino que otros trazos del mazo (anillo de El Mundo, 58 px). Si se quiere más presencia, se puede engrosar el contorno de la corona y agrandar la figura.")

hier = cartas[5]
hier["registro"] = dict(estado="generada", archivo_original="originales/11_05_el-hierofante_v1.png", archivo_final="finales/11_05_el-hierofante_v1.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1000x1500", formato="PNG", version="v1",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de El Hierofante: llave vertical con argolla con cara, vástago grueso y dos dientes cuadrados; etiqueta añadida después con herramientas/etiquetar.py.",
    notas="Aprobada a la primera y sin rehacer. Es la figura más estrecha del mazo (36 % del ancho, 93 % del alto del área central). Resolución 1000x1500 en lugar de 1024x1536; no afecta a la impresión. La cara es algo pequeña respecto a la argolla.")

ena = cartas[6]
ena["registro"] = dict(estado="generada", archivo_original="originales/12_06_los-enamorados_v1.png", archivo_final="finales/12_06_los-enamorados_v1.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1024x1536", formato="PNG", version="v1",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de Los Enamorados: corazón sólido sin cara arriba y dos círculos con cara debajo (uno sólido y otro con contorno); etiqueta añadida después con herramientas/etiquetar.py.",
    notas="Aprobada a la primera. La figura ocupa el 85 % del ancho (más que el 75 % pedido) y los círculos quedan a unos 38 px del marco; centrada en x (513.5 de 1024). Los dos círculos se tocan en un punto, como una pareja. El contorno del círculo derecho (unos 28 px) es más fino que otros trazos del mazo.")

carro = cartas[7]
carro["registro"] = dict(estado="generada", archivo_original="originales/13_07_el-carro_v1.png", archivo_final="finales/13_07_el-carro_v1.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1024x1536", formato="PNG", version="v1",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de El Carro: caja redondeada con cara y dos ruedas en aro con punto central, sin rayos; etiqueta añadida después con herramientas/etiquetar.py.",
    notas="Se generaron dos propuestas y se eligió la sencilla (v1): figura al 80 % del ancho y fiel al prompt. La alternativa (toldo con ventanas y bandera ondeante, figura al 95 % del alto) está en descartadas/: pretendía expresar mejor el significado del arcano (voluntad, dirección, avance), pero añade detalle fino (ventanas, punta de la bandera) y rompe el 'sin toldo' del prompt. El significado se transmite con la frase para leer en voz alta.")

fue = cartas[8]
fue["registro"] = dict(estado="generada", archivo_original="originales/14_08_la-fuerza_v1.png", archivo_final="finales/14_08_la-fuerza_v1.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1000x1500", formato="PNG", version="v1",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de La Fuerza: cara de león sólida con orejas, nariz y sonrisa, rodeada de una melena de festones con contorno grueso; etiqueta añadida después con herramientas/etiquetar.py.",
    notas="Aprobada a la primera. Figura al 82 % del ancho y del alto, contorno de la melena de unos 38 px. La cara con orejas redondas y nariz triangular recuerda a un osito; lo que la hace león es la melena. Resolución 1000x1500.")

erm = cartas[9]
erm["registro"] = dict(estado="generada", archivo_original="originales/15_09_el-ermitano_v1.png", archivo_final="finales/15_09_el-ermitano_v1.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1000x1500", formato="PNG", version="v1",
    fecha_generacion="2026-12-18", prompt_usado="Prompt de El Ermitaño: linterna vertical con ventana blanca y llama en forma de gota con cara; sin círculo de luz (se descartó para no parecerse a El Mundo y a La Rueda); etiqueta añadida con herramientas/etiquetar.py.",
    notas="Estado editorial: candidata. Contraste y simplicidad correctos (figura al 52 % del ancho y 95 % del alto). Reserva: la silueta (asa, tapa, cuerpo con ventana) puede leerse como un frasco o una botella, y la llama en forma de gota como una gota de agua; el símbolo de linterna no se reconoce a primera vista. Mejora posible: llama con punta curvada y más ancha en la base, o asa y base más angulosas.")

erm = cartas[9]
erm["registro"] = dict(estado="generada", archivo_original="originales/15_09_el-ermitano_v1.png", archivo_final="finales/15_09_el-ermitano_v1.png",
    generador="No verificado", modelo="No verificado", seed=None, id_generacion=None, resolucion="1000x1500", formato="PNG", version="v1",
    fecha_generacion="2026-12-24", prompt_usado="Prompt de El Ermitaño: linterna con asa, tapa, cuerpo con ventana y base, y una llama con cara dentro; se descartó el círculo de luz para no confundirla con El Mundo y La Rueda; etiqueta añadida después con herramientas/etiquetar.py.",
    notas="Aprobada con reservas. Figura al 52 % del ancho y 95 % del alto. Contraste excelente, pero la llama en forma de gota se parece a una gota de agua o de aceite y el asa cerrada con la tapa hace que la linterna recuerde un frasco. La cara es pequeña respecto a la ventana. Resolución 1000x1500.")

# ---------- Validaciones ----------
assert len(cartas) == 78
assert [c["id"] for c in cartas] == list(range(78))
for p in PALOS_ORD:
    assert sum(1 for c in cartas if c.get("palo") == p) == 14, p
ordenes = sorted(c["bebe"]["orden"] for c in cartas if c["bebe"]["orden"])
assert ordenes == list(range(1, 43)), ordenes

proyecto = dict(
    titulo="Cartas de Tarot para recién nacida (0 a 3 meses)",
    descripcion="Set de 42 tarjetas de alto contraste basadas en el Tarot: 22 Arcanos Mayores en blanco y negro y 20 Arcanos Menores con rojo y amarillo. Los textos originales de cada carta se conservan; el bloque 'bebe' de cada carta añade orden de presentación, símbolo simplificado, frase para leer en voz alta y prompts para el generador de imágenes.",
    plan=[
        dict(fase="blanco_negro", semanas="1-7 (días 1-44)", cartas=22, ritmo="una carta cada 2 días", nota="Mostrar la misma carta varias veces al día, a 20-30 cm del bebé."),
        dict(fase="color", semanas="7-13 (días 45-91)", cartas=20, ritmo="una carta cada 2-3 días", nota="Menores con rojo y amarillo siempre con contorno negro grueso; los Ases de los 4 palos primero."),
        dict(fase="repaso", semanas="13 en adelante", cartas=42, ritmo="rotar las ya vistas", nota="Los bebés reconocen más por repetición que por novedad."),
    ],
    prompt_maestro=dict(
        blanco_negro_es=prompt_bw("[símbolo]", "[symbol]")[0],
        blanco_negro_en=prompt_bw("[símbolo]", "[symbol]")[1],
        color_es=prompt_color("[símbolo]", "[symbol]", "[relleno de color del palo]", "[palo color fill]")[0],
        color_en=prompt_color("[símbolo]", "[symbol]", "[relleno de color del palo]", "[palo color fill]")[1],
        negativo_es="texto, letras, números, sombras, degradados, texturas, detalles finos, fondo gris",
        negativo_en="text, letters, numbers, shadows, gradients, textures, fine details, gray background",
    ),
    colores_por_palo={p: PALO[p]["fill_es"] for p in PALOS_ORD},
    formato="Tarjeta vertical 2:3 (1024x1536 px mínimo), marco negro grueso, franja vacía arriba (número romano) y abajo (nombre) separadas por línea gruesa. El texto se añade después, en lote, con una misma tipografía.",
    consejos=[
        "Los campos etiqueta.superior y etiqueta.inferior indican el texto que se añade a cada imagen después de generarla (no pedirlo al generador).",
        "Genera primero El Sol y úsalo como imagen de referencia de estilo para las demás; si tu generador lo permite, fija la semilla (seed).",
        "El amarillo sobre blanco casi no contrasta: conserva siempre el contorno negro grueso.",
        "Si una imagen sale cargada, añade: 'simplify to one element and thicken the outlines'.",
        "Los campos 'ilustracion' describen la carta clásica (adulta); para el generador usa 'bebe.prompt_es' o 'bebe.prompt_en'.",
    ],
)

out = dict(mazo="Tarot", version="2.0", proyecto=proyecto, cartas=cartas)
with open(str(RAIZ / "tarot_bebe.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

# CSV de prompts en orden de presentación
import unicodedata, re
sec = sorted([c for c in cartas if c["bebe"]["orden"]], key=lambda c: c["bebe"]["orden"])
cols = ["orden","dia_inicio","semana","fase","id","numero_romano","nombre","frase_padres","prompt_es","prompt_en",
        "archivo_final","estado","generador","modelo","seed","id_generacion","resolucion","formato","fecha_generacion","version_elegida","fecha_mostrada","notas"]
with open(str(RAIZ / "tarot_bebe_prompts.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(cols)
    for c in sec:
        b, r = c["bebe"], c["registro"]
        slug = re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFD", c["nombre"]).encode("ascii","ignore").decode().lower()).strip("-")
        archivo = r["archivo_final"] or f"finales/{b['orden']:02d}_{c['id']:02d}_{slug}_v1.png"
        w.writerow([b["orden"], b["dia_inicio"], b["semana"], b["fase"], c["id"], c["etiqueta"]["superior"], c["nombre"], b["frase_padres"],
                    b["prompt_es"], b["prompt_en"], archivo, r["estado"], r["generador"] or "", r["modelo"] or "", "" if r["seed"] is None else r["seed"],
                    r["id_generacion"] or "", r["resolucion"] or "", r["formato"] or "", r["fecha_generacion"] or "", r["version"] or "", "", r["notas"] or ""])
print("OK", len(cartas), "cartas;", len(sec), "en secuencia")
