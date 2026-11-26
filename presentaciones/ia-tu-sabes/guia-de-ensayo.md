# Borrador de ensayo de ¿IA tú sabes?

**Viernes 27 de noviembre de 2026. Ponencia: 10:30 a 11:10; preguntas y respuestas: 11:10 a 11:30 (hora local).** Universidad Tecnológica de Xicotepec de Juárez, Puebla. [Ubicación en Google Maps](https://www.google.com/maps/place/Universidad+Tecnol%C3%B3gica+de+Xicotepec+de+Ju%C3%A1rez/@20.237791,-97.9974912,17713m/data=!3m1!1e3!4m6!3m5!1s0x85d08602491e37a1:0x4bbea4aede57d500!8m2!3d20.237786!4d-97.9575799!16s%2Fg%2F120sdgvs)

Guion de ponencia de **40 minutos**, con una demo de diez minutos, seguido de **20 minutos para preguntas y respuestas**. La charla recorre cómo han cambiado las ideas sobre lo que pueden hacer las máquinas. Cada ejemplo plantea qué tarea delegar, cómo comprobar el resultado y qué hacer con el tiempo recuperado.

[Presentación Slidev](slidev/slides.md)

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

El mismo apunte alimenta dos actividades simultáneas. En un chat, Codex construye una herramienta que se abre en el navegador. En el otro, Codex hace de tutor. Mientras se escribe el código, el público intenta explicar la idea con sus propias palabras. Luego la sala prueba el código que acaba de generarse.

### Antes de presentar

Abre [los apuntes](demo-codex/fuente.md) y [la versión de respaldo](demo-codex/index.html). Esta última funciona abriendo el archivo en el navegador. Deja ambos chats de Codex listos y oculta las soluciones al proyectar. Desde la raíz del repositorio, crea una carpeta de trabajo y cópiale solo los apuntes.

```bash
demo_dir=$(mktemp -d /tmp/ia-tu-sabes-demo.XXXXXX)
cp presentaciones/ia-tu-sabes/demo-codex/fuente.md "$demo_dir/"
printf '%s\n' "$demo_dir"
```

Abre esa carpeta en el chat **Construcción**. En el chat **Tutoría**, pega el texto de `fuente.md` bajo el prompt. Ten lista la ventana del navegador para abrir el archivo nuevo cuando esté escrito.

### Minuto 0 a 1 · Encargo a Codex

En **Construcción**, ejecuta este prompt y cambia al chat de tutoría mientras trabaja.

> Lee `fuente.md` y crea `index.html`. Construye una herramienta de repaso en español, en un solo archivo HTML que pueda abrir directamente en el navegador, con CSS y JavaScript nativos. Usa únicamente el contenido de los apuntes. Haz tres preguntas de opción múltiple, una a la vez. En el primer fallo da solo una pista y permite otro intento. Después de un acierto o de un segundo fallo, explica la respuesta y permite avanzar. Guarda para repasar cualquier pregunta donde hubo un fallo, aunque la persona acierte después. Al terminar, incluye un botón para repetir solo esas preguntas. Implementa primero el flujo completo. Comprueba que el JavaScript sea válido y resume cómo verificar en el navegador el fallo, el reintento y el repaso. Escribe solo en esta carpeta.

### Minuto 1 a 4 · Tutoría mientras se escribe el código

En **Tutoría**, envía este prompt seguido de los apuntes.

> Usa los apuntes de abajo para hacer una tutoría oral en español. Empieza preguntando cómo se relacionan el aprendizaje automático y el profundo. Haz una pregunta a la vez y espera mi respuesta. Si me equivoco, da una pista breve sin revelar la solución y espera otro intento. Después, comprueba mi explicación con los apuntes. Para terminar, dame un caso nuevo que pueda clasificar y justificar. Responde solo en el chat.

Pide una respuesta a la sala y escríbela tal como se dijo. Si todos aciertan, ensaya de forma explícita un error típico con «son dos familias separadas». La pista que puedes usar si el tutor se adelanta es «¿qué palabra de los apuntes indica que una técnica pertenece a la otra?». Luego cambia de contexto y pide clasificar una red de muchas capas entrenada con vibraciones de un motor. Para justificarlo, la audiencia debe identificar la arquitectura y el entrenamiento con datos.

### Minuto 4 a 8 · Prueba del resultado en el navegador

Abre el `index.html` que escribió Codex. Al minuto cuatro, si todavía no se puede usar, abre la [versión de respaldo](demo-codex/index.html) e indica que es la versión preparada para mantener el ritmo. Si además falla la conexión, puedes leer la pregunta y la pista al público y hacer toda la prueba con ese archivo.

1. En la primera pregunta, marca «Son dos familias independientes». Debe aparecer una pista y debe seguir disponible el botón **Comprobar**. La aplicación todavía debe esperar la respuesta.
2. Marca «El aprendizaje profundo es una rama del automático». La explicación debe mencionar las redes de varias capas.
3. Acierta las dos preguntas restantes. En la segunda elige «Aprendizaje automático». En la tercera elige la opción que menciona la red de muchas capas.
4. Abre **Repasar pendientes**. Debe aparecer solo la primera pregunta. Explica que queda pendiente porque necesitaste una pista, aunque hayas acertado después.

### Minuto 8 a 10 · Cambio pedido por el público

Pide a alguien un contexto cotidiano. Si nadie propone uno, usa vibraciones de un motor. Pide a Codex que adapte el ejemplo de sonidos en la tercera tarjeta, conserve la explicación sobre una red de muchas capas entrenada con datos y revise que las otras dos preguntas se mantengan. Recarga y comprueba el cambio. Si falta tiempo, describe el cambio, muestra la prueba de repaso ya hecha y recoge una explicación de la audiencia.

Cierra la demo con dos preguntas. «¿Cómo supimos que la herramienta funcionaba? ¿Cómo supimos que nosotros entendimos la idea?». La primera se comprueba con el intento y el repaso. La segunda, justificando el caso nuevo con palabras propias.

## Cierre de la ponencia · 11:04 a 11:10

Deja a la vista la diapositiva de contacto y lee «Si la IA te ahorrara dos horas hoy, ¿en qué las usarías?». Deja unos segundos para pensar. Si nadie toma la palabra, comparte tu ejemplo. «Si Codex me adelanta el código de un ejercicio, usaría esas dos horas para sentarme con estudiantes y entender dónde se atoran». Invita a la audiencia a llevarse la pregunta y deja visibles tus datos de contacto.

## Preguntas y respuestas · 11:10 a 11:30

Abre el espacio para preguntas y comentarios. Si el silencio aparece, retoma una pregunta de la charla: «¿Qué tarea delegarías a una herramienta y cómo comprobarías el resultado?». Agradece al público al cerrar.

## Ejercicio breve para ensayar aparte

El [ejercicio de Python](demo-minutos.py) sirve para practicar cómo verificar una función que convierte minutos en horas. Ejecútalo con `python3 presentaciones/ia-tu-sabes/demo-minutos.py`. Sigue el caso de 59 y 60 minutos para comprobar dónde cambia la hora.
