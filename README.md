# Bitcoin desde Cero

Manual práctico de soberanía

Bruno Vaccotti · v5 · noviembre de 2026

Los datos que vencen están en [Datos al día](capitulos/01-datos-al-dia.md), actualizados al 8/12/2026. El resto de esta edición es el texto de la v5.

[![Licencia Creative Commons Attribution 4.0 International](https://licensebuttons.net/l/by/4.0/88x31.png)](https://creativecommons.org/licenses/by/4.0/deed.es)

La primera premisa para usar este manual es: dudar de todo lo que dice. En la filosofía de Bitcoin, uno de los mantras más repetidos es "Don't trust, verify". Todo lo contenido en estas páginas debe ser puesto en duda y aprobado o desaprobado con investigación propia. Gran parte de los problemas sociales que han flagelado a la humanidad tienen su origen, en buena medida, en no cuestionar lo establecido, lo escrito, lo asumido como verdad. Bitcoin llega para romper paradigmas y construir desde ahí.

## Índice

- [Cómo usar este manual](capitulos/00-como-usar-este-manual.md)
- [Datos al día (actualizado a diciembre de 2026)](capitulos/01-datos-al-dia.md)
- [Capítulo 1 · De qué hablamos cuando hablamos de dinero](capitulos/02-capitulo-1-de-que-hablamos-cuando-hablamos-de-dinero.md)
  - [CLASE 1 · EL DINERO QUE FUIMOS PERDIENDO](capitulos/02-capitulo-1-de-que-hablamos-cuando-hablamos-de-dinero.md#clase-1-el-dinero-que-fuimos-perdiendo)
  - [Desarrollo](capitulos/02-capitulo-1-de-que-hablamos-cuando-hablamos-de-dinero.md#desarrollo)
  - [Dinámica](capitulos/02-capitulo-1-de-que-hablamos-cuando-hablamos-de-dinero.md#dinámica)
  - [Repaso](capitulos/02-capitulo-1-de-que-hablamos-cuando-hablamos-de-dinero.md#repaso)
  - [Fuentes y recursos recomendados](capitulos/02-capitulo-1-de-que-hablamos-cuando-hablamos-de-dinero.md#fuentes-y-recursos-recomendados)
- [Capítulo 2 · La era fiduciaria: el dinero por decreto](capitulos/03-capitulo-2-la-era-fiduciaria-el-dinero-por-decreto.md)
  - [Desarrollo](capitulos/03-capitulo-2-la-era-fiduciaria-el-dinero-por-decreto.md#desarrollo)
  - [Dinámica](capitulos/03-capitulo-2-la-era-fiduciaria-el-dinero-por-decreto.md#dinámica)
  - [Repaso](capitulos/03-capitulo-2-la-era-fiduciaria-el-dinero-por-decreto.md#repaso)
  - [Fuentes y recursos recomendados](capitulos/03-capitulo-2-la-era-fiduciaria-el-dinero-por-decreto.md#fuentes-y-recursos-recomendados)
- [Capítulo 3 · El problema que Bitcoin resuelve](capitulos/04-capitulo-3-el-problema-que-bitcoin-resuelve.md)
  - [CLASE 2 · BITCOIN: LA RESPUESTA](capitulos/04-capitulo-3-el-problema-que-bitcoin-resuelve.md#clase-2-bitcoin-la-respuesta)
  - [Desarrollo](capitulos/04-capitulo-3-el-problema-que-bitcoin-resuelve.md#desarrollo)
  - [Dinámica](capitulos/04-capitulo-3-el-problema-que-bitcoin-resuelve.md#dinámica)
  - [Repaso](capitulos/04-capitulo-3-el-problema-que-bitcoin-resuelve.md#repaso)
  - [Fuentes y recursos recomendados](capitulos/04-capitulo-3-el-problema-que-bitcoin-resuelve.md#fuentes-y-recursos-recomendados)
- [Capítulo 4 · Las reglas del juego: 21 millones y nada más](capitulos/05-capitulo-4-las-reglas-del-juego-21-millones-y-nada-mas.md)
  - [Desarrollo](capitulos/05-capitulo-4-las-reglas-del-juego-21-millones-y-nada-mas.md#desarrollo)
  - [Dinámica](capitulos/05-capitulo-4-las-reglas-del-juego-21-millones-y-nada-mas.md#dinámica)
  - [Repaso](capitulos/05-capitulo-4-las-reglas-del-juego-21-millones-y-nada-mas.md#repaso)
  - [Fuentes y recursos recomendados](capitulos/05-capitulo-4-las-reglas-del-juego-21-millones-y-nada-mas.md#fuentes-y-recursos-recomendados)
- [Capítulo 5 · Poseer bitcoin de verdad](capitulos/06-capitulo-5-poseer-bitcoin-de-verdad.md)
  - [CLASE 3 · BITCOIN EN TU VIDA Y EN EL DEBATE](capitulos/06-capitulo-5-poseer-bitcoin-de-verdad.md#clase-3-bitcoin-en-tu-vida-y-en-el-debate)
  - [Desarrollo](capitulos/06-capitulo-5-poseer-bitcoin-de-verdad.md#desarrollo)
  - [Dinámica](capitulos/06-capitulo-5-poseer-bitcoin-de-verdad.md#dinámica)
  - [Repaso](capitulos/06-capitulo-5-poseer-bitcoin-de-verdad.md#repaso)
  - [Fuentes y recursos recomendados](capitulos/06-capitulo-5-poseer-bitcoin-de-verdad.md#fuentes-y-recursos-recomendados)
- [Capítulo 6 · Bitcoin frente a sus críticos](capitulos/07-capitulo-6-bitcoin-frente-a-sus-criticos.md)
  - [Desarrollo](capitulos/07-capitulo-6-bitcoin-frente-a-sus-criticos.md#desarrollo)
  - [Dinámica](capitulos/07-capitulo-6-bitcoin-frente-a-sus-criticos.md#dinámica)
  - [Repaso](capitulos/07-capitulo-6-bitcoin-frente-a-sus-criticos.md#repaso)
  - [Fuentes y recursos recomendados](capitulos/07-capitulo-6-bitcoin-frente-a-sus-criticos.md#fuentes-y-recursos-recomendados)
- [21 preguntas sobre Bitcoin](capitulos/08-21-preguntas-sobre-bitcoin.md)
- [Glosario](capitulos/09-glosario.md)
- [Anexo A · Test de entrada y salida](anexos/a-test-de-entrada-y-salida.md)
- [Anexo B · Materiales imprimibles](anexos/b-materiales-imprimibles.md)
- [Anexo C · Recursos rápidos con QR](anexos/c-recursos-rapidos-con-qr.md)
- [Anexo D · Hojas para llevar](anexos/d-hojas-para-llevar.md)

## Cómo citar y cómo compartir

Vaccotti, Bruno (2026). *Bitcoin desde Cero. Manual práctico de soberanía*, versión v5. <https://github.com/vaccotti/bitcoin-desde-cero>

La edición del texto es la v5 (noviembre de 2026). En esta copia, la sección «Datos al día» está actualizada al 8/12/2026; los capítulos, las preguntas, el glosario y los anexos se publican como los escribió el autor.

Se puede compartir el enlace de este repositorio, copiar el manual e adaptarlo. La licencia pide atribuir la obra a Bruno Vaccotti, indicar si se modificó y enlazar la licencia.

## Licencia

Esta obra está bajo la licencia [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es). El texto legal completo está en [LICENSE](LICENSE).

Atribución: **Bruno Vaccotti**.
