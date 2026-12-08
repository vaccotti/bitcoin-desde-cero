<!-- nav -->
[Índice](../README.md) · [Anterior: Capítulo 3 · El problema que Bitcoin resuelve](04-capitulo-3-el-problema-que-bitcoin-resuelve.md) · [Siguiente: Capítulo 5 · Poseer bitcoin de verdad](06-capitulo-5-poseer-bitcoin-de-verdad.md)
<!-- /nav -->

# Capítulo 4 · Las reglas del juego: 21 millones y nada más

*Idea central: Bitcoin es el primer bien de la historia cuya oferta no responde a nada ni a nadie.*

> Objetivos de aprendizaje — al finalizar, el participante podrá: Comprender por qué la serie de emisión converge en 21 000 000 (el cálculo a mano queda como desafío). Explicar qué es el halving y qué es el ajuste de dificultad. Argumentar por qué la oferta de Bitcoin es única en la historia. Contar la guerra del tamaño de bloque y qué demostró (opcional).

> Agenda sugerida (60 minutos) 0–5 min · Apertura: conexión con el capítulo anterior. 5–30 min · Desarrollo: solo los bloques [Núcleo]. 30–35 min · Dinámica: 21 millones en una hoja (solo el primer cálculo). 35–60 min · Taller: tu primera billetera (25 minutos, con la explicación de custodial, no custodial y Lightning al empezar). El repaso de este capítulo se hace en el bloque de preguntas abiertas de la clase (2:15–2:25).

## Desarrollo

**[Núcleo]** Aquí conviene la precisión matemática, porque la tesis de Bitcoin es matemática. La regla es simple: cada 10 minutos, en promedio, la red emite un bloque nuevo con una recompensa para el minero que lo añadió. Esa recompensa empezó en 50 bitcoin por bloque en 2009 y se reduce exactamente a la mitad cada 210 000 bloques — aproximadamente cada cuatro años — en un evento llamado halving: 50, luego 25 (2012), 12,5 (2016), 6,25 (2020), 3,125 (2024), y así sucesivamente. Pará un segundo y pensá en lo que esto significa: la política monetaria de Bitcoin fue escrita entera el primer día y publicada para todos. No hay comité que se reúna a decidir la emisión del trimestre, no hay conferencia de prensa, no hay "dependerá de los datos". Cualquier persona puede calcular hoy, con exactitud de bloque, cuántos bitcoin existirán en 2035 o en 2100. Ningún banco central del mundo puede prometer eso ni para el año que viene.

**[Núcleo]** Hacé la cuenta con la clase: es una serie geométrica convergente. La suma total es 50 × 210 000 × (1 + 1/2 + 1/4 + …) = 21 000 000. Ni uno más. Hacia el año 2140 la emisión se agota y los mineros vivirán solo de las comisiones de las transacciones. Hoy ya circula más del 95 % de todo el bitcoin que existirá jamás (ver "Datos al día"): la parte fácil de la emisión quedó atrás, y lo que resta se repartirá en cuentagotas durante más de un siglo. Desde el halving de 2024, la emisión anual de Bitcoin cayó por debajo del 1 %: menos que el oro, cuya producción minera agrega entre 1,5 % y 2 % al año. El bien digital ya es más duro que el metal que ganó la competencia milenaria del capítulo 1. Y la escasez efectiva es todavía mayor de lo que dice el número: se estima que millones de bitcoin de los primeros años se perdieron para siempre — claves extraviadas, discos en vertederos — y esas monedas no volverán. Cada bitcoin se divide en 100 000 000 de unidades mínimas llamadas satoshis: hay escasez de bitcoin, no de satoshis; cualquiera puede poseer una fracción, y nadie necesita "un bitcoin entero" para participar.

![Figura 2. Oferta acumulada y recompensa por bloque](../imagenes/figura-2-oferta-acumulada-y-halvings.png)

*Figura 2 · Oferta acumulada y recompensa por bloque: la escalera de halvings converge a 21 000 000 hacia el año 2140. A noviembre de 2026 ya se emitió el 95,8 % (≈ 20,11 millones de BTC; ver "Datos al día").*

**[Núcleo]** Compará con todo lo demás. Si el precio del oro se duplica, se abren minas y aumenta la producción: la oferta responde al precio. Ocurrió siempre: cada máximo histórico del oro desató inversiones mineras que años después inundaron el mercado de metal nuevo. Y la regla vale para cualquier bien: si sube la carne, se cría más ganado; si sube el litio, se abren salares; si suben los inmuebles, se construyen torres. Hasta las obras de un pintor muerto tienen oferta elástica: aparecen falsificaciones. Con Bitcoin ocurre lo contrario: si entran más mineros, el protocolo ajusta automáticamente la dificultad cada 2016 bloques (unas dos semanas) para que el ritmo se mantenga en 10 minutos por bloque. Que el poder de cómputo de la red se multiplique por diez no produce ni un satoshi adicional: solo produce bloques más difíciles. La oferta de Bitcoin no responde al precio, a la demanda, a un gobierno ni a una emergencia. No conocemos otro bien con una oferta tan perfectamente inelástica.

> [Núcleo] Momento Paraguay: la cuarta potencia minera del mundo Pocas veces Paraguay encabeza un ranking tecnológico global. Con Bitcoin, sí: el país concentra cerca del 5 % del hashrate mundial — unos 45 EH/s según Hashrate Index, cuarto trimestre de 2026 (ver "Datos al día") — y es el cuarto país del mundo en minería de Bitcoin, por delante de economías decenas de veces más grandes. La razón es física, no financiera: Itaipú, Yacyretá y Acaray hacen de Paraguay un país con generación eléctrica prácticamente 100 % renovable y un excedente estructural de energía que históricamente se vendía a Brasil a precios preferenciales, que el propio país consideraba injustos. Cuando China expulsó a los mineros en 2021, muchos aterrizaron acá: la minería ofreció por primera vez un comprador local para esa energía y convirtió energía sobrante en el dinero más duro del planeta. (Cómo sigue la historia, con la ANDE, en el capítulo 6.)

**[Núcleo]** ¿Quién garantiza que nadie cambie la regla de los 21 millones? No una promesa: una arquitectura. Decenas de miles de nodos en todo el mundo verifican cada bloque; un bloque que creara más monedas de las permitidas sería rechazado automáticamente, aunque lo firmara el minero más grande del planeta. Correr un nodo cuesta lo que cuesta una computadora modesta, y esa baratura es deliberada: mientras verificar sea accesible a cualquiera, el poder está repartido entre todos. Cambiar las reglas exigiría convencer a una mayoría abrumadora de usuarios, nodos y mineros, dispersos por todo el planeta, de devaluar su propio ahorro. Pensá en el incentivo: ¿quién vota por diluir lo que posee? La regla de los 21 millones no se sostiene por buena voluntad, sino porque a cada participante le conviene defenderla. La frase del ecosistema lo resume: don't trust, verify — no confíes, verificá.

**[Opcional]** Que nadie pueda cambiar las reglas no es teoría: fue puesto a prueba. Entre 2015 y 2017, la llamada guerra del tamaño de bloque enfrentó a grandes empresas, mineros e incluso algunos desarrolladores que querían modificar el protocolo. En 2017 llegaron a firmar un acuerdo en Nueva York las compañías que concentraban la mayoría del poder de minado: parecía cosa hecha. Perdieron: los usuarios y sus nodos defendieron las reglas originales, y el aumento de tamaño pactado (SegWit2x) se canceló en noviembre de 2017 sin activarse jamás. Para entonces, otro grupo de disidentes ya había creado en agosto su propia red — una bifurcación llamada Bitcoin Cash — y el mercado dictó sentencia: con los años, la copia vale una fracción mínima del original. Resultó que se podía copiar el código, pero no la red, ni su historia, ni su credibilidad. El mayor ataque interno de su historia demostró que nadie — ni empresas, ni mineros, ni gobiernos — manda en Bitcoin.

**Cierre del capítulo:** la escasez del oro es geológica; la de Bitcoin, matemática. La geología no se audita; la matemática, sí, y cualquiera puede hacerlo desde una computadora doméstica. Veintiún millones no es una cifra de marketing: es la primera promesa monetaria de la historia que no depende de quién la hizo. Y ahora, a usarlo: tu primera billetera.

## Dinámica

### 21 millones en una hoja (5 minutos)

* Cada participante toma una calculadora. Un solo cálculo en clase: si todo el bitcoin que existirá se repartiera entre los 8000 millones de habitantes del planeta, ¿cuánto tocaría por persona? (Respuesta: ~0,0026 BTC, unos 260 000 satoshis; exactamente, 262 500).

* Para casa (opcional): dividí un activo conocido (el valor de las viviendas de tu ciudad, el PIB de tu país, el oro mundial) entre 21 000 000 y pensá qué significa "todo, dividido entre 21 millones".

* Desafío (opcional, para casa): resolvé a mano la serie de emisión (50 × 210 000 × suma de 1/2^n) hasta llegar a 21 000 000. La escasez no es un eslogan: es una suma que cualquiera puede comprobar.

* Puesta en común: contrastá con la pregunta incómoda — ¿alguien puede hacer este cálculo con el dólar o el peso? ¿Cuántos existirán dentro de diez años? Nadie lo sabe; ni siquiera quienes los emiten.

  *Mensaje que debe quedar: la política monetaria de Bitcoin es verificable por cualquier persona con papel y lápiz; la del fiat no la conoce ni su propio emisor.*

### Taller: tu primera billetera (25 minutos, cierre de la Clase 2)

* **Antes de la clase:** elegí dos o tres billeteras para celular no custodiales que hayas probado vos mismo, con los criterios del Anexo B.7. Este manual no recomienda marcas: elegí con criterio y explicá por qué. Escribí sus nombres en la pizarra al empezar la clase e imprimí una hoja de respaldo por participante (Anexo B.4).

* **Probá el envío antes (comisiones):** con la billetera que vas a usar, hacé días antes el envío exacto que harás en clase y anotá cuánto llega neto. Mandar pocos sats en la cadena principal a muchas personas cuesta comisiones que pueden comerse el monto, y algunas billeteras Lightning no custodiales cobran al recibir por primera vez. Si por practicidad vas a usar una billetera Lightning custodial, decilo de entrada: sirve para el primer contacto, pero no es autocustodia.

* **En la pausa (antes del taller):** cada participante descarga la app desde la tienda oficial de su teléfono, verificando el nombre del desarrollador y desconfiando de copias con nombres parecidos. Así el taller no depende del wifi del lugar. Quien no tenga un teléfono compatible o prefiera no instalar nada acompaña a un compañero: nadie está obligado.

* **Minutos 0–4 · Tres conceptos antes de tocar nada:** custodial (una empresa tiene las llaves; lo que ves es un saldo en su base de datos), no custodial (las claves y la frase semilla se generan en tu celular y solo vos las tenés) y Lightning (una red de pagos construida encima de Bitcoin para montos chicos, en segundos y con comisiones mínimas; muchas billeteras Lightning son custodiales). La pregunta clave antes de instalar cualquier cosa: ¿me da una frase semilla? Si no te la da, no son tus llaves.

* **Minutos 4–14 · Crear y respaldar:** al crear la billetera, cada uno escribe las 12 palabras a mano en su hoja de respaldo, en orden. Nada de fotos, capturas, notas del teléfono ni nubes. La hoja se va a casa con su dueño y no se muestra a nadie, tampoco al facilitador.

* **Minutos 14–22 · Recibir los primeros sats:** cada uno genera una dirección (o factura Lightning) de recepción y el facilitador envía a quien quiera el monto que ya probó: es el primer premio del curso y la prueba de que la billetera funciona.

* **Minutos 22–25 · Cierre del taller:** quien no terminó, termina con ayuda de su equipo en el bloque de preguntas que sigue.

* **Tarea para la Clase 3:** traer la billetera instalada y dejar la hoja de respaldo guardada en casa. Como refuerzo, leer las hojas para llevar D.2 (billeteras), D.3 (Lightning) y D.4 (checklist de la transacción de prueba).

  *Mensaje que debe quedar: hoy dejaste de hablar de Bitcoin y empezaste a usarlo; tus llaves, tu responsabilidad.*

## Repaso

Este repaso se hace en el bloque de preguntas abiertas de la Clase 2 (2:15–2:25).

1. ¿Qué es el halving, cada cuánto ocurre y cuál fue la recompensa inicial y la actual?

2. (Desafío opcional) Demostrá con la serie geométrica por qué el total converge a 21 000 000.

3. ¿Qué es el ajuste de dificultad y por qué hace que la oferta de bitcoin sea única en la historia?

4. ¿Quién puede cambiar la regla de los 21 millones? (Opcional) Explicá qué ocurrió en la guerra del tamaño de bloque.

## Fuentes y recursos recomendados

### Libros

* **Si leés una sola cosa:** Knut Svanholm, Bitcoin: todo dividido entre 21 millones: la escasez absoluta explicada en capítulos cortos.

* Saifedean Ammous, El patrón Bitcoin — los capítulos centrales sobre dinero duro y preferencia temporal. [ES · Intermedio]

* Knut Svanholm, Bitcoin: todo dividido entre 21 millones (edición en español disponible; original: Bitcoin: Everything Divided by 21 Million) — la síntesis filosófica de la escasez absoluta. [ES · Intermedio]

* Jonathan Bier, The Blocksize War (2021) — la batalla interna que probó que nadie controla Bitcoin. [EN · Intermedio]

* Andreas M. Antonopoulos, Mastering Bitcoin — capítulos sobre minería y consenso. [EN · Avanzado]

### Podcasts

* Podcast "Bitcoin en Español" (Daniel Vargas) — episodios sobre halvings y política monetaria. [ES · Inicial]

* Podcast "Lunaticoin" — entrevistas sobre minería y nodos. [ES · Intermedio]

### Videos y documentales

* Canal de Andreas Antonopoulos (aantonop) en YouTube — charlas clásicas sobre la regla de los 21 millones y la descentralización. [EN · Intermedio]

* Explorador mempool.space — no es un video: es la red en vivo. Mostralo en clase: bloques, emisión y comisiones en tiempo real. [ES · Inicial]

* Documental "Banking on Bitcoin" (2016) — la consolidación de Bitcoin frente al sistema bancario. [EN · Inicial]

---

<!-- nav -->
[Índice](../README.md) · [Anterior: Capítulo 3 · El problema que Bitcoin resuelve](04-capitulo-3-el-problema-que-bitcoin-resuelve.md) · [Siguiente: Capítulo 5 · Poseer bitcoin de verdad](06-capitulo-5-poseer-bitcoin-de-verdad.md)
<!-- /nav -->
