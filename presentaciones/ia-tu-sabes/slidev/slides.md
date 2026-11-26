---
theme: default
title: "¿IA tú sabes? Explorando la inteligencia artificial y su impacto"
author: Raúl Eduardo González Argote
aspectRatio: 16/9
canvasWidth: 980
colorSchema: dark
fonts:
  provider: none
transition: fade
class: cover-page
---

<div class="imprint">InsightBloom</div>

# ¿IA tú sabes?

<p class="cover-subtitle">Explorando la inteligencia<br>artificial y su impacto</p>
<p class="byline">Raúl Eduardo González Argote</p>

<img class="cover-photo" src="./assets/images/portada.jpg" alt="Ilustración de una sala de cómputo con equipos de mediados del siglo XX">

<!--
Abre con la pregunta: ¿en qué año creen que empezamos a hablar de máquinas capaces de pensar?
La imagen de portada es una ilustración generada para esta charla.
-->

---
class: story-page
---

<div class="split">
<div>

<div class="imprint">Universidad Veracruzana</div>

# Tres estudiantes y un reto

Un equipo de Sistemas se prepara para una competencia regional de programación.

<p class="takeaway">¿Qué cuenta como saber resolver un problema?</p>

</div>
<img class="team-photo" src="./assets/images/equipo-uv.jpg" alt="Los tres integrantes del equipo de la Universidad Veracruzana">
</div>

<!--
Cuenta la anécdota con los detalles que recuerdes. Úsala para preguntar qué distingue tener una solución de poder explicarla y adaptarla. La foto viene de la presentación original.
-->

---
class: paper
---

<div class="split book">
<div>

<div class="imprint">1949 · Antes de Dartmouth</div>

# Giant Brains,<br>or Machines That Think

<p class="lead">Edmund C. Berkeley</p>

Berkeley presentó computadoras como ENIAC al público y se preguntó qué podrían hacer esas máquinas por la sociedad.

</div>
<figure>
<img src="./assets/images/giant-brains.jpg" alt="Cubierta de Giant Brains, or Machines That Think, de Edmund C. Berkeley">
</figure>
</div>

<!--
El libro describe máquinas de cálculo y reflexiona sobre el alcance social de la computación. La expresión «cerebros gigantes» recupera el lenguaje de la época. La publicación antecede al proyecto de Dartmouth.
Fuente y cubierta digitalizada: https://www.gutenberg.org/ebooks/68991
-->

---
---

# Más de siete décadas de IA

<ol class="timeline">
<li><strong>1949</strong><b>Berkeley</b><span>Publica <em>Giant Brains</em>.</span></li>
<li><strong>1950</strong><b>Turing</b><span>Propone el juego de imitación.</span></li>
<li><strong>1955–56</strong><b>Dartmouth</b><span>La propuesta usa el término. En 1956 se celebra el taller.</span></li>
<li><strong>1980</strong><b>Searle</b><span>Plantea la habitación china.</span></li>
<li><strong>1997</strong><b>Deep Blue</b><span>Vence a Kaspárov en ajedrez.</span></li>
<li><strong>2011</strong><b>Watson</b><span>Gana en <em>Jeopardy!</em></span></li>
<li><strong>2022</strong><b>ChatGPT</b><span>Sale como vista previa pública.</span></li>
</ol>

<!--
Son hitos seleccionados. Turing plantea «¿Pueden pensar las máquinas?» y reformula la discusión mediante un juego de imitación. McCarthy y sus colegas usaron el término en la propuesta de 1955 para el encuentro de 1956.
Fuentes:
https://www.gutenberg.org/ebooks/68991
https://academic.oup.com/mind/article/LIX/236/433/986238
https://ai.dartmouth.edu/founding-and-future-ai
https://doi.org/10.1017/S0140525X00005756
https://www.ibm.com/history/early-games
https://openai.com/index/chatgpt/
-->

---
class: paper
---

# La caja china

<p class="lead">John Searle imaginó una habitación donde alguien responde en chino siguiendo un manual.</p>

<div class="room-flow" role="group" aria-label="Entra una pregunta en chino, la persona busca la regla que coincide y sale la respuesta en chino">
<div class="room-edge"><b>Entrada</b><span class="glyph" lang="zh">你好吗？</span><small>¿Cómo estás?</small></div>
<span class="arrow" aria-hidden="true">→</span>
<div class="room"><b>Dentro de la habitación</b><p>Una persona que desconoce el chino busca los símbolos en un manual y copia la respuesta indicada.</p></div>
<span class="arrow" aria-hidden="true">→</span>
<div class="room-edge"><b>Salida</b><span class="glyph" lang="zh">我很好。</span><small>Estoy bien.</small></div>
</div>

<p class="takeaway">¿Qué nos dice una respuesta correcta sobre la comprensión?</p>

<!--
También se conoce como la habitación china. En el experimento, la persona no conoce el chino. Las traducciones del gráfico son para el público. Ejemplo simplificado, creado para ilustrar el mecanismo.
Pregunta al público si su respuesta cambia al considerar la habitación completa (persona, manual y reglas). Es una objeción discutida en el artículo, no una conclusión cerrada sobre los sistemas actuales.
Fuente: John R. Searle, Minds, Brains, and Programs (1980): https://doi.org/10.1017/S0140525X00005756
-->

---
---

# Watson en <em>Jeopardy!</em>

<div class="split watson">
<div>
<div class="big-year">2011</div>
<p class="lead">IBM Watson venció a Ken Jennings y Brad Rutter en un concurso televisado de preguntas y respuestas.</p>
</div>
<div class="process">
<div><b>Lee la pista</b><span>Identifica qué clase de respuesta pide.</span></div>
<div><b>Busca evidencia</b><span>Encuentra y compara respuestas candidatas.</span></div>
<div><b>Estima su confianza</b><span>Decide si vale la pena responder.</span></div>
</div>
</div>

<!--
En Jeopardy!, el concurso presenta pistas y los concursantes formulan la respuesta como pregunta. DeepQA se diseñó para responder preguntas de dominio abierto. La función del sistema en el concurso era específica, aunque las categorías podían ser muy variadas. Deep Blue, otro proyecto de IBM, competía en ajedrez.
Fuentes: https://research.ibm.com/publications/introduction-to-this-is-watson y https://www.ibm.com/history/watson-jeopardy
-->

---
class: paper
---

# Técnicas y alcance de la IA

<div class="columns">
<section>
<h2>¿Cómo aprende un modelo?</h2>
<p>El <strong>aprendizaje automático</strong> ajusta modelos a partir de datos. El <strong>aprendizaje profundo</strong> usa redes neuronales de varias capas.</p>
<p>La <strong>IA generativa</strong> produce contenido como texto, imágenes o audio.</p>
</section>
<section>
<h2>¿Qué capacidades evaluamos?</h2>
<p>Un sistema puede rendir bien en una tarea concreta, como jugar ajedrez.</p>
<p>La <strong>inteligencia artificial general</strong> plantea la capacidad de desenvolverse en una amplia variedad de tareas.</p>
</section>
</div>

<!--
La lámina original presentaba IA fuerte y débil. En filosofía, «IA fuerte» tiene un sentido específico en Searle: la tesis de que un programa adecuado constituye por sí mismo una mente. Aquí distinguimos técnicas, capacidad para una tarea y el concepto de IA general.
-->

---
class: paper
---

# Los oficios cambian con la tecnología

<div class="jobs">
<section>
<h2>Las «chicas del cable»</h2>
<img src="./assets/images/operadoras.jpg" alt="Operadoras trabajando frente a un conmutador telefónico">
<p>Conectaban llamadas con cables. La marcación directa automatizó la conexión.</p>
</section>
<section>
<h2>Faroleros</h2>
<div class="lamplighter">
<img src="./assets/images/farolero.jpg" alt="Farolero encendiendo una lámpara de la calle en Londres">
<p>Estos veladores encendían cada farol a mano. El alumbrado eléctrico volvió innecesaria esa ronda.</p>
</div>
</section>
</div>

<p class="takeaway">En ambos casos, el servicio siguió y cambió la forma de prestarlo.</p>
<p class="image-credit">Operadoras: <a href="https://www.loc.gov/item/92517708/">Library of Congress</a>. Farolero: autor desconocido, <a href="https://commons.wikimedia.org/wiki/File:Un_allumeur_de_r%C3%A9verb%C3%A8res._Londres_vers_1900.jpg">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.</p>

<!--
«Chicas del cable» se usa aquí como referencia a las operadoras de central, no a la ficción televisiva. El cambio fue gradual y quedaron funciones de atención telefónica y mantenimiento de alumbrado. Londres conserva algunos faroles de gas y personal que los mantiene.
Fuentes: https://blog.nationalmuseum.ch/en/2019/12/please-connect-me-automating-our-telephone-exchanges/ y https://www.londonmuseum.org.uk/collections/london-stories/gas-lamps-illuminated-london/
-->

---
---

# ¿Qué cambia en un puesto?

<div class="columns">
<section>
<h2>Un puesto reúne tareas</h2>
<p>Preparar un borrador, verificar datos, hablar con un cliente y responder por la decisión final son tareas distintas.</p>
</section>
<section>
<h2>La adopción cambia el reparto</h2>
<p>Si la IA acelera los borradores, el equipo puede dedicar más tiempo a resolver el problema del cliente. También puede cambiar el número de personas que necesita para hacer el trabajo.</p>
</section>
</div>

<p class="takeaway">¿Quién gana tiempo y quién necesita apoyo para adaptarse?</p>

<!--
Retoma la reflexión de la charla original sobre el empleo. Automatizar una tarea puede rediseñar un puesto, reducir la demanda de algunos perfiles o generar otras funciones. Importan la formación y las decisiones de cada organización. El ejemplo del borrador es hipotético.
Fuente: https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure
-->

---
class: paper
---

# El auto como herramienta

<div class="columns">
<section>
<h2>En la pista</h2>
<p>Un grupo reducido de atletas compite por velocidad. Medir cuánto tarda cada persona es parte del deporte.</p>
</section>
<section>
<h2>En la vida diaria</h2>
<p>Usamos el auto para trasladarnos y llevar cosas con más comodidad. Quien conduce elige el destino.</p>
</section>
</div>

<p class="takeaway">Con la IA pasa algo parecido. Podemos ahorrar tiempo y dedicarlo al trabajo donde aportamos valor.</p>

<!--
Invita a pensar en un trayecto cotidiano. Usar un auto tiene sentido si resuelve la necesidad del viaje. Con la IA, empieza por el resultado que quieres conseguir y considera cuándo te ayuda. La competencia de velocidad funciona aquí como ejemplo, sin estimar cuántas personas compiten en el mundo.
-->

---
---

# El criterio sigue siendo humano

<div class="columns">
<section>
<h2>¿Qué le delego?</h2>
<p>Un primer borrador, ideas para explorar o una explicación para comparar.</p>
</section>
<section>
<h2>¿De qué me hago cargo?</h2>
<p>Verifico datos, decido qué compartir y reviso lo que entrego. Si el ejercicio busca practicar una habilidad, hago el primer intento por mi cuenta.</p>
</section>
</div>

<!--
Vuelve a la anécdota de programación. Usa dos contextos distintos: practicar para aprender y resolver una tarea real con herramientas permitidas. Pregunta qué parte haría cada persona y con qué criterio evaluaría el resultado.
-->

---
class: paper
---

# Las decisiones detrás del uso de IA

<div class="ethics">
<p><strong>Datos.</strong> ¿Qué voy a compartir y quién puede acceder a ello?</p>
<p><strong>Autoría.</strong> ¿Qué fuentes, permisos y créditos requiere lo que voy a publicar?</p>
<p><strong>Recursos.</strong> ¿Qué beneficio espero de este uso frente al tiempo, la energía y el costo que implica?</p>
</div>

<!--
Recupera las preguntas de la versión original sobre acceso, privacidad, creatividad e impacto ambiental. Descargar un modelo y ejecutarlo localmente es una decisión distinta de tener acceso al código, los pesos o los datos de entrenamiento. En autoría conviene examinar el uso concreto y la publicación que se quiere hacer.
-->

---
---

# Construir y estudiar con Codex

<p class="lead">Diez minutos. Los mismos apuntes sobre aprendizaje automático y profundo.</p>

<div class="columns">
<section>
<h2>Codex escribe el código</h2>
<p>Convierte los apuntes en una herramienta que hace preguntas, da pistas y permite repasar los errores.</p>
</section>
<section>
<h2>La sala practica con un tutor</h2>
<p>Mientras se escribe el código, un segundo chat guía una respuesta y propone un caso nuevo.</p>
</section>
</div>

<!--
Minutos 0 a 4. El guion completo y los dos prompts están en guia-de-ensayo.md. Abre un chat Construcción con una carpeta que contenga solo demo-codex/fuente.md. Lanza el encargo y pasa al chat Tutoría mientras Codex escribe. Pega los mismos apuntes y usa las respuestas de la sala.
Pregunta de inicio: ¿cómo se relacionan el aprendizaje automático y el profundo? Si hace falta una pista, señala la palabra «rama» en los apuntes. Pide a alguien que explique la relación con sus palabras.
-->

---
class: paper
---

# Prueba y mejora en vivo

<div class="columns">
<section>
<h2>Prueba del código</h2>
<p>Provocamos un error, pedimos una pista y comprobamos que el repaso solo muestra esa pregunta.</p>
</section>
<section>
<h2>Prueba de comprensión</h2>
<p>La sala propone un ejemplo nuevo. Lo incorporamos y justificamos qué técnica se usó.</p>
</section>
</div>

<p class="takeaway">¿Cómo sabemos que funciona? ¿Cómo sabemos que aprendimos?</p>

<!--
Minutos 4 a 8. Abre el index.html generado. Si al minuto cuatro todavía no se puede usar, muestra demo-codex/index.html como versión preparada. Elige primero «Son dos familias independientes» y comprueba que aparece una pista. Acierta después y completa la ronda. Solo la primera pregunta debe aparecer en Repasar pendientes.
Minutos 8 a 10. Pide un contexto al público. Por ejemplo, una red de muchas capas que distingue vibraciones de un motor. Pide a Codex que actualice la tercera pregunta, recarga y comprueba el cambio. La respuesta se justifica por la red de muchas capas entrenada con datos.
-->

---
class: paper
---

# Fuentes para seguir explorando

<ul class="reading">
<li><a href="https://www.gutenberg.org/ebooks/68991">Edmund C. Berkeley · <em>Giant Brains, or Machines That Think</em> (1949)</a></li>
<li><a href="https://academic.oup.com/mind/article/LIX/236/433/986238">Alan Turing · <em>Computing Machinery and Intelligence</em> (1950)</a></li>
<li><a href="https://ai.dartmouth.edu/founding-and-future-ai">Dartmouth · Los orígenes del campo de la IA</a></li>
<li><a href="https://doi.org/10.1017/S0140525X00005756">John R. Searle · <em>Minds, Brains, and Programs</em> (1980)</a></li>
<li><a href="https://www.ibm.com/history/watson-jeopardy">IBM · Watson en <em>Jeopardy!</em></a></li>
<li><a href="https://blog.nationalmuseum.ch/en/2019/12/please-connect-me-automating-our-telephone-exchanges/">Museo Nacional Suizo · Automatización de las centrales telefónicas</a></li>
<li><a href="https://www.londonmuseum.org.uk/collections/london-stories/gas-lamps-illuminated-london/">London Museum · Faroles de gas y alumbrado eléctrico</a></li>
<li><a href="https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure">OIT · IA generativa y exposición ocupacional (2025)</a></li>
</ul>

---
class: cover-page closing
---

<div class="imprint">InsightBloom</div>

# Si la IA te ahorrara diez minutos hoy, ¿en qué los usarías?

<p class="lead">Piensa en una tarea de esta semana y comparte tu ejemplo.</p>

<div class="closing-contact">
<p><strong>Raúl Eduardo González Argote</strong></p>
<ul>
<li><a href="mailto:rafex@rafex.dev">rafex@rafex.dev</a></li>
<li><a href="https://www.linkedin.com/in/soft-architect-raul-gonzalez">LinkedIn</a></li>
<li><a href="https://github.com/rafex">github.com/rafex</a></li>
<li><a href="https://theworldofrafex.blog/">theworldofrafex.blog</a></li>
</ul>
</div>

<!--
Lee la pregunta en voz alta y deja unos segundos para pensar. Si nadie toma la palabra, comparte un ejemplo: «Mientras Codex armaba el repaso, pudimos escuchar cómo alguien explicaba la idea y darle una pista». Invita a una persona a compartir su ejemplo y deja esta diapositiva visible durante la conversación.
-->
