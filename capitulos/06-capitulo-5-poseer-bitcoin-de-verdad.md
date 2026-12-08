<!-- nav -->
[Índice](../README.md) · [Anterior: Capítulo 4 · Las reglas del juego: 21 millones y nada más](05-capitulo-4-las-reglas-del-juego-21-millones-y-nada-mas.md) · [Siguiente: Capítulo 6 · Bitcoin frente a sus críticos](07-capitulo-6-bitcoin-frente-a-sus-criticos.md)
<!-- /nav -->

## CLASE 3 · BITCOIN EN TU VIDA Y EN EL DEBATE

> Agenda de la Clase 3 (2 h 30 min = 150 minutos) 0:00–0:05 (5 min) · Bienvenida, dudas de los tickets y verificación de que todos tienen su billetera. 0:05–1:05 (60 min) · Capítulo 5, incluida la demo en vivo. 1:05–1:15 (10 min) · Pausa. 1:15–2:10 (55 min) · Capítulo 6 (su cierre pasa al cierre del curso). 2:10–2:20 (10 min) · Test de salida (Anexo A). 2:20–2:30 (10 min) · Cierre único del curso: palabras de cierre (final del capítulo 6), ticket 3-2-1 con una acción para los próximos 30 días, premio en sats al equipo ganador, canal de seguimiento y despedida. Total: 5 + 60 + 10 + 55 + 10 + 10 = 150 minutos.

> Guía del facilitador · Clase 3 Materiales: los tres mensajes de estafa del Anexo B.5 listos para proyectar, una billetera de demostración sin fondos para la frase de ejemplo, dos billeteras Lightning con saldo mínimo, las hojas para llevar del Anexo D impresas, test de salida impreso y el premio en sats. Pregunta difícil: "¿Cuánto debería comprar?". Respuesta corta: el curso no da recomendaciones de inversión; la regla es empezar con montos que no te quiten el sueño y nunca con dinero que vas a necesitar. Pregunta difícil: "¿Es legal en Paraguay?". Respuesta corta: no es moneda de curso legal y el BCP advierte sobre sus riesgos, pero tenerlo no está prohibido; hay reglas para las empresas del sector y obligaciones fiscales que conviene consultar con un profesional (ver el recuadro del capítulo 5). Error frecuente: guardar la frase semilla en una foto "solo por un rato". Insistí: la frase no se digitaliza nunca. Seguimiento: ofrecé un canal (grupo o mail) para acompañar la acción de los 30 días del último ticket.

---

# Capítulo 5 · Poseer bitcoin de verdad

*Idea central: por primera vez en la historia, tu patrimonio puede caber en doce palabras — pero la soberanía exige responsabilidad.*

> Objetivos de aprendizaje — al finalizar, el participante podrá: Explicar qué son la clave privada y la frase semilla, y por qué el respaldo escrito es obligatorio. Distinguir custodia de autocustodia con los casos Mt. Gox, FTX y Chipre. Aplicar los cuatro pasos para poseer bitcoin con seguridad, incluida la verificación de la dirección. Detectar al menos tres señales de estafa y nombrar los riesgos reales de tener bitcoin.

> Agenda sugerida (60 minutos) 0–5 min · Apertura: pregunta detonante ("¿Dónde está tu dinero ahora mismo, y quién puede congelarlo?"). 5–25 min · Desarrollo: solo los bloques [Núcleo]. 25–40 min · Dinámica: la frase de 12 palabras y el detector de estafas. 40–50 min · Demo en vivo con la transacción de prueba (o mempool.space si no hay conexión). 50–60 min · Repaso en voz alta y mensaje que debe quedar.

## Desarrollo

**[Núcleo]** Poseer bitcoin no es tener archivos en el teléfono. Las monedas nunca salen de la cadena de bloques: lo que vos tenés es el derecho exclusivo a moverlas. Técnicamente, poseer bitcoin es conocer un secreto: una clave privada, un número enorme que solo vos conocés y que autoriza los pagos. ¿Qué tan enorme? Unas 10⁷⁷ combinaciones, cerca de la cantidad estimada de átomos del universo observable: adivinarla no es difícil, es físicamente absurdo. La analogía del buzón ayuda: tu dirección es un buzón transparente donde cualquiera puede depositar; la clave privada es la única llave que lo abre. Y podés demostrar que tenés la llave — firmando una transacción — sin mostrársela jamás a nadie.

**[Núcleo]** En la práctica, nadie anota un número de 256 bits: las billeteras generan una frase semilla de 12 o 24 palabras comunes, elegidas de una lista estándar de 2048. Esa frase es tu bitcoin: quien la conoce, controla las monedas; quien la pierde, las pierde para siempre. Pará un segundo y pensá en lo que esto habilita: por primera vez en la historia, una persona puede cruzar una frontera con todo su patrimonio en doce palabras. Para un refugiado que huye con lo puesto, es la diferencia entre empezar de nuevo con sus ahorros y empezar de cero. Pero ojo: la memoria es un complemento, nunca el único respaldo. La frase va escrita a mano (Anexo B.4), porque no hay "olvidé mi contraseña", ni servicio al cliente, ni gerente: es el precio y el privilegio de la soberanía.

**[Núcleo]** De ahí sale la frase más repetida del ecosistema: not your keys, not your coins — si no tenés las llaves, no son tus monedas. Si dejás bitcoin en un exchange, no tenés bitcoin: tenés una promesa de esa empresa. Y las promesas, ya lo vimos en el capítulo 2, tienen historial: Mt. Gox perdió en 2014 unos 850 000 bitcoin de sus clientes, y FTX usó los fondos depositados y quebró en días en 2022. Los exchanges sirven para comprar y vender, pero son cajas fuertes ajenas llenas de dinero ajeno. La tabla lo resume:

|  | Custodia (exchange) | Autocustodia (tus llaves) |
| :---- | :---- | :---- |
| ¿Quién tiene las llaves? | La empresa (exchange, banco, app) | Vos |
| ¿Qué posees realmente? | Una promesa de la empresa | Las monedas, sin intermediario |
| ¿Pueden congelarlo o confiscarlo? | Sí: basta una orden o una quiebra | No sin tu cooperación |
| ¿Qué pasa si la empresa quiebra? | Sos un acreedor más (Mt. Gox, FTX) | Nada: tus monedas no dependen de ella |
| ¿Qué pasa si perdés el acceso? | Soporte técnico (a veces) | Tu respaldo de la frase semilla es todo |

> [Opcional] Historia real: Chipre, 2013 — el dinero que no era tuyo En marzo de 2013, Chipre rescató a sus bancos quitando directamente el dinero de las cuentas: los depósitos no garantizados del Banco de Chipre perdieron hasta el 47,5 % de su valor. Sin aviso, sin juicio, sin posibilidad de retirar antes: los ahorristas se enteraron por las noticias. Quien tenía su dinero en el banco descubrió que era un acreedor del banco, no un propietario. Es la demostración europea y moderna del lema de este capítulo: si no tenés las llaves, no son tus monedas.

**[Núcleo]** La práctica ordenada tiene cuatro pasos. Primero, empezar con poco: los errores de aprendizaje tienen que costar un café, no tus ahorros. Segundo, elegir la billetera según el monto: de celular para montos chicos, de hardware para el ahorro serio (hoja D.2). Tercero, el respaldo: la frase, en papel o metal, nunca en fotos, nubes o correos, idealmente en dos copias y en dos lugares. Pensá también en la herencia: una frase que nadie más puede encontrar protege tu bitcoin incluso de tus herederos, y ese no es el objetivo. Cuarto, la verificación: antes de mover montos relevantes, mandá una cantidad mínima de prueba, verificá en pantalla la dirección completa y confirmá además que los primeros y los últimos seis caracteres coincidan con los de la billetera que recibe: hay malware que cambia la dirección en el portapapeles. El paso a paso está en la hoja D.4 y se ve en la demo.

**[Núcleo]** Y la parte de seguridad que nadie puede saltarse: las estafas. Acá el eslabón débil no es la criptografía, que nadie rompió: sos vos. Regla de oro: nadie legítimo te va a pedir jamás tu frase semilla — ni "soporte técnico", ni el exchange, ni un "asesor", ni una app que promete "sincronizar" tu billetera. Desconfiá de quien promete rendimientos, de los grupos que "duplican" monedas, de los sorteos de famosos que piden que envíes primero y de cualquier urgencia: el que te apura no quiere que pienses. Bitcoin no promete nada; quien promete rendimientos en nombre de Bitcoin está estafando.

> [Opcional] Alerta: estafas frecuentes en América Latina (para proyectar o leer en casa) • Falsos traders y "mentores" por WhatsApp, Telegram o Instagram que prometen ganancias diarias y piden que deposites en su plataforma. • Plataformas de inversión clonadas o inventadas: muestran ganancias en pantalla, pero nunca te dejan retirar sin pagar antes "impuestos" o "comisiones". • Esquemas piramidales que pagan "rendimientos" en cripto con el dinero de los que entran después. • Robo de línea (SIM swap): el estafador duplica tu chip y recibe tus códigos por SMS. Usá una app de autenticación, no el SMS. • "Recuperadores de fondos" que contactan a víctimas de estafas anteriores y les cobran por recuperar lo perdido. • Apps falsas de billeteras en las tiendas y anuncios patrocinados que imitan sitios reales. • Billeteras de hardware de segunda mano o que llegan con una frase semilla ya impresa: se descartan siempre. • Videos falsos (deepfakes) de famosos o políticos que "regalan" bitcoin.

> [Opcional] Momento Paraguay: regulación e impuestos (actualizado a noviembre de 2026) Banco Central del Paraguay (BCP): las criptomonedas no son moneda de curso legal ni tienen fuerza cancelatoria: la única es el guaraní. El BCP advierte que no cuentan con garantía del Estado y que pueden perder su valor por volatilidad, fraude o hackeo. SEPRELAD: los proveedores de servicios de activos virtuales (intercambio, custodia, transferencia y minería, entre otros) deben inscribirse como sujetos obligados en materia de prevención de lavado (Resolución N.º 88/2023, registro SIRO). La inscripción no es una licencia ni una garantía: antes de usar una plataforma, pedile su constancia de inscripción y verificala ante la SEPRELAD (el procedimiento público de consulta del registro queda a confirmar). ANDE y minería: la minería opera con contratos y tarifas específicas de la ANDE. En noviembre de 2026 la ANDE anunció la revisión de esos contratos, que vencen el 31 de diciembre de 2027 (ver "Datos al día"). La conexión clandestina a la red para minar se persigue penalmente. Impuestos y valores: las ganancias por compraventa de bitcoin o por minería pueden estar alcanzadas por los impuestos a la renta (IRP o IRE, según el caso): a confirmar con un profesional contable. La Ley 7572/2025 del mercado de valores, promulgada el 7 de noviembre de 2025, podría alcanzar a ciertos tokens que representan derechos; bitcoin no es automáticamente un valor y la reglamentación está pendiente: a confirmar con un profesional legal. Aviso: este recuadro es informativo, no asesoramiento legal ni tributario. Las normas cambian: verificá siempre la versión vigente en las fuentes oficiales (BCP, SEPRELAD, ANDE, DNIT).

### Riesgos reales: volatilidad y lo que nadie debería ocultarte

**[Núcleo]** Bitcoin es una herramienta de libertad, no una promesa de ganancia. Su precio es volátil: cayó más de un 75 % en cuatro ocasiones (2011, 2014, 2018 y 2022), y mientras se escribe esta edición cotiza cerca de un 50 % por debajo de su máximo de octubre de 2025 (ver "Datos al día"). Quien compró en el pico y necesita vender hoy, pierde la mitad. La tesis de largo plazo no te protege de eso: te protegen el tiempo y la prudencia.

Las reglas prácticas son simples: no uses dinero que vas a necesitar en los próximos años, no te endeudes para comprar, no mires el precio todos los días y decidí tu horizonte antes de comprar, no después de una caída. Y conocé los demás riesgos:

* **Pérdida de acceso:** sin frase semilla no hay recuperación. Es el riesgo número uno de quien empieza.

* **Riesgo de terceros:** exchanges que quiebran, congelan cuentas o son hackeados.

* **Riesgo regulatorio y fiscal:** las reglas pueden cambiar, y las obligaciones tributarias son tuyas.

* **Riesgo físico y de privacidad:** no cuentes cuánto tenés. Quien presume de bitcoin se convierte en blanco.

* **Riesgo tecnológico:** errores en billeteras, actualizaciones mal hechas y, a largo plazo, la computación cuántica (ver capítulo 6).

**Cierre del capítulo, y una nota de honestidad del facilitador:** este manual enseña a entender y manejar Bitcoin; no es asesoría financiera ni recomendación de inversión. Bitcoin te devuelve el control total sobre tu dinero, y el control total no se comparte con nadie: ni los beneficios ni las culpas. La decisión y la responsabilidad son tuyas — que es, exactamente, el punto de todo esto.

## Dinámica

### La frase de 12 palabras y el detector de estafas (15 minutos)

* Mostrá en pantalla una frase semilla ficticia de 12 palabras (generada para la clase, sin fondos reales). Explicá que esas palabras son una "cuenta bancaria portátil": quien las tiene, tiene el patrimonio.

* **Advertencia de seguridad:** generá la frase de ejemplo en una billetera que nunca vaya a tener fondos y borrala al terminar. Nunca proyectes, fotografíes, dictes ni escribas en la pizarra una frase real, y no le pidas a nadie que muestre la suya: ni en clase, ni al facilitador, ni a ningún "soporte técnico".

* Ejercicio rápido en parejas: uno memoriza 4 palabras y las dicta al otro al minuto siguiente. Después, la pregunta: ¿qué pasaría si solo confiaras en tu memoria — un accidente, una enfermedad, diez años sin usarla? Cerrá con la hoja de respaldo (B.4): la memoria es un complemento, nunca el único respaldo.

* Segunda parte: proyectá los tres mensajes del Anexo B.5 (un falso soporte que pide la semilla, un grupo que promete duplicar bitcoin, un "asesor" con rendimientos garantizados). La clase vota cuáles son estafa y por qué.

* Puesta en común: consoliden juntos las reglas — la semilla nunca se comparte, las promesas de rendimiento son estafa, la prisa es la señal de alarma.

  *Mensaje que debe quedar: la autocustodia es libertad con responsabilidad; tu frase semilla es tu bóveda.*

### Demo en vivo: el dinero moviéndose y la transacción de prueba (10 minutos, Clase 3)

Si el grupo y el lugar lo permiten, cerrá la experiencia con una demostración real:

* Antes de la clase, instalá dos billeteras Lightning (la red de pagos rápidos que se presentó en el taller), por ejemplo una en tu teléfono y otra en el de un asistente, y cargá una cantidad mínima: unos pocos miles de guaraníes convertidos en satoshis bastan.

* Proyectá la pantalla y seguí en vivo el checklist de la transacción de prueba (hoja D.4): tocá "Recibir", copiá la dirección o mostrá el QR, verificá la dirección completa y sus primeros y últimos seis caracteres, mandá un monto mínimo y mostrá la confirmación. El pago llega en segundos, sin banco, sin horario, sin permiso.

* Invitá a un voluntario a recibir satoshis en la billetera que instaló en la Clase 2. Ese momento — recibir dinero de verdad, sin intermediarios — es el que nadie olvida.

* Si no hay conexión o el grupo es grande, la alternativa es mostrar mempool.space en vivo: los bloques cerrándose en tiempo real ante la clase.

  *Mensaje que debe quedar: Bitcoin no es una promesa de futuro; es una red funcionando ahora, y cualquiera puede verificarlo.*

## Repaso

1. Completá: la clave privada es el `__________` que autoriza a mover tus bitcoin, y la frase semilla son `__________` palabras de las que se derivan todas tus claves.

2. Explicá el lema "not your keys, not your coins" con el caso de Mt. Gox o el de FTX.

3. Ordená los cuatro pasos: respaldo, empezar con poco, verificación con un monto de prueba, elegir billetera. ¿Qué se revisa en la dirección antes de enviar?

4. ¿Cuáles de estos mensajes son estafa? a) "Soporte: necesitamos tus 12 palabras"; b) "Duplicamos tu bitcoin en 24 horas"; c) "Tu asesor te garantiza un 3 % diario". Nombrá además un riesgo real de tener bitcoin y cómo mitigarlo.

## Fuentes y recursos recomendados

### Libros

* **Si leés una sola cosa:** Matías Depresbiteris, Entendiendo Bitcoin: los primeros pasos, en español y sin tecnicismos.

* Matías Depresbiteris, Entendiendo Bitcoin (2020) — explicación sencilla en español para los primeros pasos. [ES · Inicial]

* Yan Pritzker, Inventemos Bitcoin — las claves y la semilla explicadas desde cero. [ES · Inicial]

* Andreas M. Antonopoulos, Mastering Bitcoin — capítulos sobre claves, direcciones y billeteras. [EN · Avanzado]

### Podcasts

* Podcast "Lunaticoin" — episodios dedicados a autocustodia y seguridad para principiantes. [ES · Inicial]

* Podcast "Bitcoin en Español" (Daniel Vargas) — episodios recientes sobre autocustodia, nodos y alertas de seguridad. [ES · Inicial]

### Videos y documentales

* Canal de Lunaticoin en YouTube — guías prácticas de autocustodia, incluida la serie gratuita "Misión Autocustodia" (semillabitcoin.com es su mentoría paga, junto con Arkad). [ES · Inicial]

* Canal de Andreas Antonopoulos (aantonop) — charlas sobre claves, semillas y el significado de "not your keys". [EN · Intermedio]

---

<!-- nav -->
[Índice](../README.md) · [Anterior: Capítulo 4 · Las reglas del juego: 21 millones y nada más](05-capitulo-4-las-reglas-del-juego-21-millones-y-nada-mas.md) · [Siguiente: Capítulo 6 · Bitcoin frente a sus críticos](07-capitulo-6-bitcoin-frente-a-sus-criticos.md)
<!-- /nav -->
