# Borrador de ensayo de ¿IA tú sabes?

Guion de unos **35 minutos**, con una demo de diez minutos. La idea que recorre la charla es que llevamos décadas explorando qué pueden hacer las máquinas. En cada uso de IA conviene decidir qué tarea delegar, cómo comprobar el resultado y qué valor aporta el tiempo recuperado.

[Presentación Slidev](slidev/slides.md)

## Apertura · 0 a 3 min

**Portada y anécdota de la UV.** «¿En qué año creen que alguien escribió un libro sobre máquinas que piensan?» Toma un par de respuestas. Cuenta el reto de programación con los detalles que recuerdes. Usa la anécdota para preguntar qué diferencia hay entre tener una solución y poder explicarla o adaptarla.

## Historia y comprensión · 3 a 11 min

**Berkeley y la cronología.** «En 1949, Edmund Berkeley ya hablaba de “cerebros gigantes”. El libro explicaba computadoras de su época y se preguntaba cómo afectarían a la sociedad». Señala en la línea del tiempo que Turing propuso el juego de imitación en 1950 y que la propuesta de Dartmouth usó el término *inteligencia artificial* en 1955, antes del taller de 1956.

**La caja china.** Recorre el dibujo de izquierda a derecha. Entra una pregunta, alguien que desconoce el chino consulta el manual y sale una respuesta apropiada. Pregunta al público qué evidencia necesitaría para atribuirle comprensión. Searle formuló un argumento filosófico. Una de las respuestas posibles es considerar el sistema entero, incluida la persona y sus reglas.

**Watson.** En 2011, el sistema de IBM analizó pistas, comparó respuestas posibles y estimó su confianza durante el concurso. Su victoria en *Jeopardy!* muestra el alcance de un sistema construido para una tarea concreta. Pregunta qué información necesitaríamos para juzgar su desempeño en una tarea distinta.

## Técnicas y alcance · 11 a 14 min

Explica el aprendizaje automático como el ajuste de modelos con datos. El aprendizaje profundo pertenece a esa familia y usa redes neuronales de varias capas. La IA generativa describe una clase de resultados, como texto o imágenes. La inteligencia artificial general plantea una pregunta distinta sobre la amplitud de capacidades de un sistema.

## Oficios, herramientas y criterio · 14 a 21 min

**Las operadoras y los faroleros.** En ambos casos, el servicio continuó. La marcación directa cambió cómo se conectaban las llamadas y la iluminación eléctrica redujo la necesidad de encender faroles a mano. Luego usa el caso de un equipo que delega el primer borrador de un mensaje. Pregunta quién verifica los datos, quién atiende al cliente y quién responde por el resultado.

**El auto.** «En una pista importa quién llega primero. En un viaje cotidiano el auto me ayuda a llegar a donde elegí ir». Pasa de la velocidad al destino. Si quieres practicar una habilidad, haz un primer intento por tu cuenta. Si quieres completar una tarea, define qué ayuda te serviría y cómo revisarías lo que recibas.

**Decisiones de uso.** Pide un ejemplo de datos que la audiencia evitaría compartir. Cierra este bloque con tres preguntas para cualquier uso concreto. ¿Qué datos comparto? ¿Qué voy a publicar y a quién debo dar crédito? ¿Vale la pena el costo de hacerlo así?

## Demo con Codex · 21 a 31 min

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

## Cierre · 31 a 35 min

Las fuentes quedan antes del cierre para poder dejar visible la diapositiva de contacto. Lee en voz alta «Si la IA te ahorrara diez minutos hoy, ¿en qué los usarías?». Deja unos segundos para pensar. Si nadie toma la palabra, comparte tu ejemplo. «Si la IA me ayuda a escribir el primer borrador de una función, puedo dedicar esos minutos a probar casos que habría pasado por alto». Invita a alguien a plantear su propia tarea y di cómo podrían seguir en contacto.

## Ejercicio breve para ensayar aparte

El [ejercicio de Python](demo-minutos.py) sirve para practicar cómo verificar una función que convierte minutos en horas. Ejecútalo con `python3 presentaciones/ia-tu-sabes/demo-minutos.py`. Sigue el caso de 59 y 60 minutos para comprobar dónde cambia la hora.
