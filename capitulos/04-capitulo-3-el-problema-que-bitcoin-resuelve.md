<!-- nav -->
[Índice](../README.md) · [Anterior: Capítulo 2 · La era fiduciaria: el dinero por decreto](03-capitulo-2-la-era-fiduciaria-el-dinero-por-decreto.md) · [Siguiente: Capítulo 4 · Las reglas del juego: 21 millones y nada más](05-capitulo-4-las-reglas-del-juego-21-millones-y-nada-mas.md)
<!-- /nav -->

## CLASE 2 · BITCOIN: LA RESPUESTA

> Agenda de la Clase 2 (2 h 30 min = 150 minutos) 0:00–0:05 (5 min) · Bienvenida y respuesta a las dudas de los tickets de la Clase 1. Escribí en la pizarra los nombres de las billeteras del taller. 0:05–1:05 (60 min) · Capítulo 3. 1:05–1:15 (10 min) · Pausa: cada participante descarga la billetera elegida desde la tienda oficial. 1:15–2:15 (60 min) · Capítulo 4: 35 minutos de contenido y dinámica corta + 25 minutos del taller "Tu primera billetera". 2:15–2:25 (10 min) · Repaso del capítulo 4 y preguntas abiertas (apoyate en las "21 preguntas"). 2:25–2:30 (5 min) · Ticket de salida (3-2-1) y tarea para la Clase 3. Total: 5 + 60 + 10 + 60 + 10 + 5 = 150 minutos.

> Guía del facilitador · Clase 2 Materiales: calculadoras o teléfonos, la lista de pagos del libro contable (B.6) y hojas en blanco, mempool.space abierto en el proyector, hojas de respaldo impresas (B.4), las 2 o 3 billeteras del taller elegidas con los criterios de B.7 y una billetera propia con saldo para el taller (con el envío ya ensayado). Pregunta difícil: "¿Y si Satoshi aparece y vende sus monedas?". Respuesta corta: se le atribuye alrededor de un millón de bitcoin, según los análisis de la cadena. Si los vendiera, el precio podría caer un tiempo, pero no cambiaría ninguna regla: el protocolo no obedece a su creador. Pregunta difícil: "¿Quién decide que sean 21 millones?". Respuesta corta: está en el código que verifican los nodos; cambiarlo exigiría que la mayoría de los usuarios acepte diluir su propio ahorro. Error frecuente: creer que hay que comprar "un bitcoin entero". Mostrá los satoshis desde el primer minuto.

---

# Capítulo 3 · El problema que Bitcoin resuelve

*Idea central: por primera vez en la historia, existe escasez digital sin necesidad de confiar en nadie.*

> Objetivos de aprendizaje — al finalizar, el participante podrá: Explicar el problema del doble gasto y por qué frenó al dinero digital por décadas. Nombrar a los precursores (Chaum, Back, Wei Dai, Szabo) y al movimiento cypherpunk. Describir las tres piezas de Bitcoin: cadena de bloques, prueba de trabajo y nodos. Explicar por qué Bitcoin no tiene jefe y qué significa eso.

> Agenda sugerida (60 minutos) 0–5 min · Apertura: pregunta detonante ("¿Por qué no podemos mandar dinero por mensaje como mandamos una foto?"). 5–30 min · Desarrollo: solo los bloques [Núcleo]. 30–45 min · Dinámica: el libro contable del aula. 45–55 min · Repaso en voz alta, por equipos. 55–60 min · Mensaje que debe quedar y puente al capítulo 4.

## Desarrollo

**[Núcleo]** Durante décadas, muchos intentaron crear dinero digital. Todos chocaron con el mismo muro: el problema del doble gasto. Un archivo digital se copia infinitamente — pensá en una foto o una canción: enviarla no es entregarla, es duplicarla —; si un billete digital puede copiarse, puede gastarse dos veces, y un dinero que se gasta dos veces no es dinero. La única solución conocida era un intermediario central — un banco, una empresa — que llevara la contabilidad y dijera quién tiene qué. Eso reproducía el problema de siempre: había que confiar en alguien. Y los dos capítulos anteriores ya te contaron cómo termina esa película: quien controla el registro puede diluirlo, censurarlo o congelarlo. Un banco puede bloquear tu cuenta, un gobierno puede confiscar tu saldo, una empresa puede quebrar con tu dinero adentro. El intermediario no era un detalle técnico del dinero digital: era su talón de Aquiles.

**[Núcleo]** No fue por falta de intentos brillantes. David Chaum creó DigiCash en los años noventa, con una criptografía elegante que permitía pagos privados — pero dependía de su empresa, y cuando la empresa quebró en 1998, el dinero murió con ella. Adam Back inventó Hashcash en 1997, un sistema para frenar el spam obligando a la computadora a gastar trabajo real antes de enviar un correo: ahí nació la prueba de trabajo. Wei Dai propuso b-money y Nick Szabo diseñó Bit Gold en 1998, ambos imaginando registros distribuidos sin autoridad central, pero sin resolver cómo lograr que miles de desconocidos se pusieran de acuerdo sobre una única versión de la verdad. Todos aportaron piezas del rompecabezas — criptografía, prueba de trabajo, registros distribuidos — pero ninguno resolvió el doble gasto sin un punto central de confianza. Detrás de estos experimentos estaba el movimiento cypherpunk: criptógrafos convencidos de que la privacidad y la libertad en la era digital no se piden, se construyen con matemática. Su manifiesto de 1993 lo decía sin rodeos: los cypherpunks escriben código. No peticiones, no lobby: código.

**[Núcleo]** El 31 de octubre de 2008 — mientras los gobiernos rescataban bancos con el dinero de todos —, alguien bajo el seudónimo de Satoshi Nakamoto publicó en una oscura lista de correo de criptografía un documento de nueve páginas: "Bitcoin: A Peer-to-Peer Electronic Cash System". Las primeras respuestas fueron escépticas: los veteranos de la lista habían visto morir demasiados dineros digitales. El 3 de enero de 2009 puso en marcha la red y dejó un mensaje grabado para siempre en su primer bloque: el titular de ese día del periódico The Times — "Chancellor on brink of second bailout for banks" ("El ministro de finanzas, al borde del segundo rescate a los bancos"). No era decoración: era la declaración de propósitos, y de paso la prueba de que el bloque no pudo crearse antes de esa fecha. Días después, el 12 de enero, Satoshi envió la primera transacción de la historia a Hal Finney, el criptógrafo que había respondido al anuncio con una frase que envejeció mejor que ninguna otra: "Bitcoin parece una idea muy prometedora". Bitcoin nació en plena crisis financiera como respuesta al sistema que estudiamos en el capítulo anterior.

> [Opcional] Historia real: las pizzas más caras de la historia El 22 de mayo de 2010, el programador Laszlo Hanyecz pagó 10 000 bitcoin por dos pizzas. Era la primera compra de bienes reales con bitcoin y demostraba que el experimento funcionaba: alguien aceptó esas monedas digitales a cambio de comida. Hoy esa fecha se celebra cada año como el "Bitcoin Pizza Day". La anécdota divierte, pero su lección es seria: todo dinero empieza valiendo casi nada, y su monetización es un proceso que se vive en tiempo real. La pregunta de la clase no es cuánto valían esas pizzas entonces, sino qué convierte algo en dinero: que alguien lo acepte.

**[Núcleo]** ¿Cómo funciona sin jefe? Tres piezas encajan. Primero, la cadena de bloques: un libro contable público donde se registran todas las transacciones, copiado en miles de computadoras del mundo; cualquiera puede descargarlo y verificarlo, y cada diez minutos, en promedio, se le añade una página nueva. Segundo, la minería con prueba de trabajo: los mineros compiten resolviendo un problema matemático que consume energía real; el ganador añade el siguiente bloque de transacciones y cobra una recompensa. El problema se ajusta solo: si entran más mineros, se vuelve más difícil; si salen, más fácil, de modo que el ritmo de diez minutos se mantiene sin que nadie lo administre. Falsificar la historia exigiría rehacer todo ese trabajo más rápido que el resto del mundo combinado: la energía gastada es el muro que protege el registro, y ese muro cuesta hoy miles de millones de dólares en hardware y electricidad. Tercero, los nodos: miles de computadoras independientes que verifican que cada bloque cumple las reglas, y que cualquier persona puede correr en una máquina modesta desde su casa. Un minero con todo el poder de cómputo del planeta no puede crear bitcoin de más: los nodos rechazarían su bloque sin pestañear. Los mineros proponen; los nodos disponen.

**[Opcional]** El resultado es sutil y revolucionario: por primera vez existe un bien digital que no puede copiarse, cuya emisión sigue reglas públicas e inmutables, y que funciona sin empresa, sin director ejecutivo y sin servidor central. La red opera sin interrupciones prácticamente desde su nacimiento, sin oficinas, sin mesa de ayuda y sin un solo feriado en más de quince años. Satoshi entregó el código, participó dos años y desapareció en 2011 sin gastar sus monedas — alrededor de un millón de bitcoin, según los análisis de la cadena, que siguen intactos, a la vista de todos, como prueba de que el creador no vino a cobrar. Compará eso con toda la historia monetaria anterior: cada emperador que acuñó, cada banco central que emitió, se sirvió primero. Aquí el fundador renunció al privilegio y luego renunció a existir. No hay a quién arrestar, a quién presionar ni a quién sobornar. La confianza fue reemplazada por verificación.

**Cierre del capítulo:** Bitcoin no es "una app de pagos" ni "una tecnología blockchain": es la solución a un problema de treinta años — escasez digital sin terceros de confianza — resuelta con criptografía, energía e incentivos. Los precursores pusieron las piezas; Satoshi las hizo encajar y se fue. La próxima hora la dedicamos a la regla más importante de todas: cuántos bitcoin existirán y por qué nadie puede cambiarlo.

## Dinámica

### El libro contable del aula (15 minutos)

* Dividí la clase en grupos de 4–5. Cada grupo recibe una hoja en blanco: es su copia del "libro contable" del aula, con el saldo inicial ficticio de cada cuenta (Anexo B.6).

* Durante 5 minutos, los participantes anuncian en voz alta pagos entre ellos ("Ana paga 3 a Luis"). Todos los grupos anotan todos los movimientos en su copia. Con más de 15 personas, mejor que el facilitador lea la lista de 12 pagos del Anexo B.6, que ya incluye el intento de doble gasto.

* Al final, los grupos comparan sus libros. Cualquier discrepancia aparece a la vista: así funciona un registro replicado que todos auditan.

* Variante tramposa: un participante intenta "gastar dos veces" anunciando dos pagos con el mismo saldo. El grupo que lo detecta primero hace el papel de nodo honesto.

* Puesta en común: la cadena de bloques es exactamente esto — un libro contable que todos copian y verifican — más un mecanismo (la prueba de trabajo) que hace carísimo falsearlo.

  *Mensaje que debe quedar: Bitcoin reemplaza "confiá en el banco" por "verificalo vos mismo".*

## Repaso

1. ¿Qué es el problema del doble gasto y por qué los intentos anteriores de dinero digital requerían un intermediario?

2. ¿Qué mensaje dejó Satoshi en el bloque génesis y qué declaraba con él?

3. Completá: la cadena de bloques es un libro contable `__________`; la prueba de trabajo hace `__________` falsificar el registro; los nodos `__________` que cada bloque cumpla las reglas.

4. ¿Por qué se dice que Bitcoin no tiene "a quién arrestar"? ¿Qué importancia tiene eso?

## Fuentes y recursos recomendados

### Libros

* **Si leés una sola cosa:** Yan Pritzker, Inventemos Bitcoin: reconstruye Bitcoin paso a paso, sin tecnicismos.

* Yan Pritzker, Inventemos Bitcoin (edición en español disponible; original: Inventing Bitcoin, 2019) — reconstrucción didáctica paso a paso; ideal para esta clase. [ES · Inicial]

* Satoshi Nakamoto, Bitcoin: A Peer-to-Peer Electronic Cash System (2008) — el whitepaper original; nueve páginas que cambiaron la historia del dinero. Traducción al español en bitcoin.org. [ES · Intermedio]

* Phil Champagne (ed.), El libro de Satoshi (edición en español disponible; original: The Book of Satoshi, 2014) — todos los escritos de Satoshi comentados. [ES · Intermedio]

* Aaron van Wirdum, The Genesis Book (2024) — la historia de los cypherpunks y los precursores de Bitcoin. [EN · Intermedio]

* Andreas M. Antonopoulos, Mastering Bitcoin — la referencia técnica por excelencia, pensada para programadores. [EN · Avanzado]

### Podcasts

* Podcast "Lunaticoin" — episodios sobre historia y fundamentos técnicos de Bitcoin. [ES · Intermedio]

* Podcast "Un Podcast Sobre Bitcoin" (Alberto Mera) — episodios sobre la historia de Bitcoin, Satoshi y su contexto. [ES · Inicial]

### Videos y documentales

* Video "But how does bitcoin actually work?" (3Blue1Brown, YouTube) — la mejor animación de 26 minutos sobre cómo funciona el protocolo. [EN, subtítulos en español · Intermedio]

* Documental "The Rise and Rise of Bitcoin" (2014) — los primeros años de la red, contados desde dentro. [EN · Inicial]

---

<!-- nav -->
[Índice](../README.md) · [Anterior: Capítulo 2 · La era fiduciaria: el dinero por decreto](03-capitulo-2-la-era-fiduciaria-el-dinero-por-decreto.md) · [Siguiente: Capítulo 4 · Las reglas del juego: 21 millones y nada más](05-capitulo-4-las-reglas-del-juego-21-millones-y-nada-mas.md)
<!-- /nav -->
