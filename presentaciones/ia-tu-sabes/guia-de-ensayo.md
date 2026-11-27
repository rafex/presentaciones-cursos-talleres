# Borrador de ensayo de ¿IA tú sabes?

**Viernes 27 de noviembre de 2026. Ponencia: 10:30 a 11:10; preguntas y respuestas: 11:10 a 11:30 (hora local).** Universidad Tecnológica de Xicotepec de Juárez, Puebla. [Ubicación en Google Maps](https://www.google.com/maps/place/Universidad+Tecnol%C3%B3gica+de+Xicotepec+de+Ju%C3%A1rez/@20.237791,-97.9974912,17713m/data=!3m1!1e3!4m6!3m5!1s0x85d08602491e37a1:0x4bbea4aede57d500!8m2!3d20.237786!4d-97.9575799!16s%2Fg%2F120sdgvs)

Guion de ponencia de **40 minutos**, con una demo de diez minutos, seguido de **20 minutos para preguntas y respuestas**. La charla recorre cómo han cambiado las ideas sobre lo que pueden hacer las máquinas. Cada ejemplo plantea qué tarea delegar, cómo comprobar el resultado y qué hacer con el tiempo recuperado.

[Presentación Slidev](slidev/slides.md)

## Claves visuales para ensayar

El logotipo Rafex aparece como **marca de agua discreta** en las láminas interiores; sirve para identificar la presentación, no como contenido que debas explicar. La portada y el cierre conservan el logotipo completo. Las palabras en **negritas y color de acento** son recordatorios para la exposición: úsalas como anclas y desarrolla la idea con tus propias palabras.

| Tramo visual | Palabra o secuencia para recordar | Idea que debes desarrollar |
| --- | --- | --- |
| Reto de programación | **saber resolver** | Distinguir obtener una respuesta de entender el problema y poder adaptarse. |
| Drozhzhin | **autómatas → tarea** | Pasar de imitar movimientos a cumplir una tarea concreta, como encender un faro. |
| Automatización soviética | **desempleo → liberar tiempo** | Presentar la postura de Drozhzhin y preguntar quién recibe el tiempo que ahorra una máquina. |
| Berkeley y Simon | **elección por reglas → situaciones complejas** | En 1949 ya se imaginaban máquinas que comparan, siguen instrucciones y eligen; la interpretación amplia seguía abierta. |
| Reconocedor de voz | **captar → buscar → responder** | Señales, patrones y una acción cuando aparece una coincidencia. |
| Caja china | **entrada → manual → salida** | Una respuesta apropiada no resuelve por sí sola la pregunta de si hubo comprensión. |
| Watson | **lee → busca evidencia → estima confianza** | Mostrar un sistema potente para una tarea delimitada y la importancia de medir su resultado. |
| Cambio de oficios | **marcación directa / alumbrado eléctrico** | Desaparecieron tareas manuales concretas; los servicios continuaron de otra manera. |
| Puestos y auto | **borrador → verificar → destino** | Delegar partes del trabajo, revisar el resultado y usar el tiempo para aportar valor. |
| Demo | **Codex construye / tutor acompaña** | Hacer dos tareas en paralelo, probar lo creado en InsightBloom y comprobar lo aprendido. |

En la cronología aparecen los años junto con el tiempo transcurrido hasta 2026. Úsala para que el público compare la distancia entre 1935, 1949 y los hitos posteriores; no la leas como una lista completa de toda la historia de la IA.

## Apertura · 10:30 a 10:33

**Portada y anécdota de la UV.** «Gracias por recibirme en la Universidad Tecnológica de Xicotepec de Juárez. Les quiero contar de un reto de programación que me hizo pensar en qué significa saber resolver un problema». Cuenta el reto con los detalles que recuerdes. Luego pregunta «¿En qué año creen que alguien escribió un libro sobre máquinas que piensan?». Toma un par de respuestas y pasa a la historia.

## Historia y comprensión · 10:33 a 10:44

Usa la flecha derecha para revelar las etapas del reconocedor de Berkeley, los pares de hitos de la cronología y el recorrido de la caja china. En Watson, revela la búsqueda de evidencia antes de la estimación de confianza.

**Drozhzhin y la automatización soviética.** Dedica unos dos minutos a *Разумные машины* (*Máquinas razonables*). La primera edición es de 1935 y los pasajes de la charla están tomados de la edición ampliada de 1936. En los capítulos I y II, Drozhzhin pasa del autómata de relojería que hace una demostración al «robot» que cumple una tarea concreta, como encender un faro. En el capítulo VII, sigue el trabajo de una panadería industrial. Las máquinas amasan y porcionan, y el panadero pasa a vigilar el proceso. Al final del capítulo proyecta fábricas con muchos menos trabajadores.

El libro salió durante el segundo plan quinquenal de la URSS (1933–1937). Drozhzhin esperaba que la automatización liberara tiempo para la ciencia, el arte o el deporte bajo el socialismo, mientras atribuía el desempleo al uso capitalista de las máquinas. Presenta esa interpretación como la postura del autor y enlázala con la pregunta de la charla. «Cuando una tarea se automatiza, ¿quién se queda con el tiempo ganado?». [Edición de 1936, caps. I, II y VII](https://sheba.spb.ru/za/razumnye-mashiny-1936.htm) · [Informe de la OIT de 1934](https://www.ilo.org/public/libdoc/ilo/P/09608/09608%281934-50%29.pdf)

**Berkeley y los “cerebros gigantes”.** Dedica unos tres minutos a tres momentos del libro de 1949. En el capítulo 1, pp. 7–8, Berkeley cuenta que una máquina puede examinar un resultado y elegir. Distingue esas operaciones de interpretar una situación compleja, algo que consideraba pendiente. En el capítulo 3, pp. 22–40, explica cómo construir a Simon, una máquina didáctica de relés y cinta perforada. Usa su ejemplo de selección. «Si 2 es mayor que 0, elige 2. En caso contrario, elige 3». Simon ilustra cómo representar una regla y hacer que un circuito la ejecute. Si preguntan por algo más allá de la aritmética, el capítulo 9 describe una calculadora que comprueba casos de verdad lógica. [Capítulo 1](https://gutenberg.pglaf.org/cache/epub/68991/pg68991-images.html#Page_7) · [Capítulo 3](https://gutenberg.pglaf.org/cache/epub/68991/pg68991-images.html#CHAPTER_3) · [Capítulo 9](https://gutenberg.pglaf.org/cache/epub/68991/pg68991-images.html#CHAPTER_9)

En el capítulo 11, pp. 185–188, Berkeley imagina transcribir voz y describe un reconocedor más general. Propone comparar observaciones con patrones conocidos, buscar regularidades y reaccionar cuando se alcanza una coincidencia suficiente. Ahí se asoman preguntas que hoy asociamos con la IA. ¿Cómo representa la máquina lo que observa? ¿Cómo decide que ha reconocido algo? Su propuesta usa instrumentos, reglas y programas. Cuando dice que una máquina «aprende» lo que le dicen en el capítulo 1, habla de recibir instrucciones. Para pasar a Searle, pregunta qué podemos inferir de una transcripción correcta. Señala en la cronología que el juego de imitación de Turing llegó en 1950 y la propuesta de Dartmouth en 1955. [Capítulo 11 y esquema del reconocedor](https://gutenberg.pglaf.org/cache/epub/68991/pg68991-images.html#CHAPTER_11)

**La caja china.** Recorre el dibujo de izquierda a derecha. Entra una pregunta, alguien que desconoce el chino consulta el manual y sale una respuesta apropiada. Pregunta al público qué evidencia necesitaría para atribuirle comprensión. Searle formuló un argumento filosófico. Una de las respuestas posibles es considerar el sistema entero, incluida la persona y sus reglas.

**Watson.** En 2011, el sistema de IBM analizó pistas, comparó respuestas posibles y estimó su confianza durante el concurso. Su victoria en *Jeopardy!* muestra el alcance de un sistema construido para una tarea concreta. Pregunta qué información necesitaríamos para juzgar su desempeño en una tarea distinta.

## Técnicas y alcance · 10:44 a 10:47

Explica el aprendizaje automático como el ajuste de modelos con datos. El aprendizaje profundo pertenece a esa familia y usa redes neuronales de varias capas. La IA generativa describe una clase de resultados, como texto o imágenes. La inteligencia artificial general plantea una pregunta distinta sobre la amplitud de capacidades de un sistema.

## Oficios, herramientas y criterio · 10:47 a 10:54

**Las operadoras y los faroleros.** En ambos casos, el servicio continuó. La marcación directa cambió cómo se conectaban las llamadas y la iluminación eléctrica redujo la necesidad de encender faroles a mano. Luego usa el caso de un equipo que delega el primer borrador de un mensaje. Pregunta quién verifica los datos, quién atiende al cliente y quién responde por el resultado.

**El auto.** «En una pista importa quién llega primero. En un viaje cotidiano el auto me ayuda a llegar a donde elegí ir». Pasa de la velocidad al destino. Si quieres practicar una habilidad, haz un primer intento por tu cuenta. Si quieres completar una tarea, define qué ayuda te serviría y cómo revisarías lo que recibas.

**Decisiones de uso.** Pide un ejemplo de datos que la audiencia evitaría compartir. Cierra este bloque con tres preguntas para cualquier uso concreto. ¿Qué datos comparto? ¿Qué voy a publicar y a quién debo dar crédito? ¿Vale la pena el costo de hacerlo así?

## Demo con Codex · 10:54 a 11:04

La audiencia verá dos tareas en paralelo: Codex adapta un portal didáctico y, en otro chat, guía una tutoría. El resultado de construcción se copia al IDE web de InsightBloom, donde se previsualiza y se publica como página temporal.

El portal preparado está en [`IB-git/recursos/portal-ia-tu-sabes/`](https://github.com/rafex/IB-git/tree/main/recursos/portal-ia-tu-sabes). Ahí están el `index.html` base y una guía de preparación. La publicación de InsightBloom exige un workspace activo con permiso **Publicar página temporal**. Confirma ese permiso y deja el archivo base dentro del IDE antes de la charla.

### Antes de presentar

Abre [los apuntes](demo-codex/fuente.md) y deja a la vista el workspace del IDE web de InsightBloom con el portal base. Abre dos chats de Codex: **Construcción** y **Tutoría**. Comprueba antes que el botón **Publicar página temporal** esté visible y que el portal cargue en la vista previa.

En **Construcción**, abre el repositorio `IB-git` y ubica `recursos/portal-ia-tu-sabes/index.html`. En **Tutoría**, pega el texto de `demo-codex/fuente.md` después del prompt. Ten abierto en InsightBloom el archivo `index.html` del workspace de publicación.

### Minuto 0 a 1 · Encargo a Codex

En **Construcción**, ejecuta este prompt y cambia al chat de tutoría mientras trabaja.

> En `recursos/portal-ia-tu-sabes/index.html`, adapta la pregunta final y añade una nota breve que conecte el portal con el uso de IA que proponga el público. Conserva el resto del portal y su diseño adaptable. No añadas dependencias, JavaScript, formularios, iframes ni recursos externos. Devuelve solo el fragmento HTML actualizado y señala dónde pegarlo.

### Minuto 1 a 4 · Tutoría en paralelo

En **Tutoría**, envía este prompt seguido de los apuntes.

> Usa los apuntes de abajo para hacer una tutoría oral en español. Empieza preguntando cómo se relacionan el aprendizaje automático y el profundo. Haz una pregunta a la vez y espera mi respuesta. Si me equivoco, da una pista breve sin revelar la solución y espera otro intento. Después, comprueba mi explicación con los apuntes. Para terminar, dame un caso nuevo que pueda clasificar y justificar. Responde solo en el chat.

Pide una respuesta a la sala y escríbela tal como se dijo. Si todos aciertan, ensaya de forma explícita un error típico con «son dos familias separadas». La pista que puedes usar si el tutor se adelanta es «¿qué palabra de los apuntes indica que una técnica pertenece a la otra?». Luego cambia de contexto y pide clasificar una red de muchas capas entrenada con vibraciones de un motor. Para justificarlo, la audiencia debe identificar la arquitectura y el entrenamiento con datos.

### Minuto 4 a 8 · Revisión del portal en el IDE

Pega el fragmento de Codex en el `index.html` del IDE web y guarda. Abre la vista previa, muestra el cambio personalizado y pide a la audiencia resolver el reto de comprensión incluido. Si el evento no permite publicar, conserva la vista previa como demostración y sigue con la conversación.

### Minuto 8 a 10 · Publicación en InsightBloom

Pide a una persona abrir **Publicar página temporal**. Copien la URL y ábranla en otra pestaña. Explica que el IDE envió una instantánea estática del portal y que la publicación puede revocarse o expira según la configuración del evento. Si falta tiempo, muestra el resultado y deja la URL visible.

Cierra la demo con dos preguntas. «¿Qué tarea delegamos?» y «¿Cómo comprobamos que el resultado nos sirve?».

## Cierre de la ponencia · 11:04 a 11:10

Deja a la vista la diapositiva de contacto y lee «Si la IA te ahorrara dos horas hoy, ¿en qué las usarías?». Deja unos segundos para pensar. Si nadie toma la palabra, comparte tu ejemplo. «Si Codex me adelanta el código de un ejercicio, usaría esas dos horas para sentarme con estudiantes y entender dónde se atoran». Invita a la audiencia a llevarse la pregunta y deja visibles tus datos de contacto.

## Preguntas y respuestas · 11:10 a 11:30

Abre el espacio para preguntas y comentarios. Si el silencio aparece, retoma una pregunta de la charla: «¿Qué tarea delegarías a una herramienta y cómo comprobarías el resultado?». Agradece al público al cerrar.

## Ejercicio breve para ensayar aparte

El [ejercicio de Python](demo-minutos.py) sirve para practicar cómo verificar una función que convierte minutos en horas. Ejecútalo con `python3 presentaciones/ia-tu-sabes/demo-minutos.py`. Sigue el caso de 59 y 60 minutos para comprobar dónde cambia la hora.
