#!/usr/bin/env python3
"""Arma y comprueba el libro «Bitcoin desde Cero».

Sin argumentos, comprueba el libro ya escrito: enlaces relativos, imágenes,
ausencia de anclas de Google Docs y de base64, y que el texto de cada
sección coincida con la huella guardada.

Con ``--escribir --fuente RUTA`` regenera el libro desde el export de
Google Docs y vuelve a comprobarlo contra ese export.
"""

from __future__ import annotations

import argparse
import hashlib
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FUENTE_CC = Path("/tmp/bookbuild/cc-by-4.0.txt")

# Consulta del 8 de diciembre de 2026.
# Precio: CoinGecko, last_updated 2026-12-08T17:50:53Z.
# Altura: mempool.space /api/blocks/tip/height, el mismo día.
PRECIO_USD = 46815
ATH_USD = 126080
ATH_FECHA = "6/10/2025"
ALTURA = 979311
CONSULTA = "8/12/2026"
PRECIO_HORA = "17:50 UTC"

IMAGENES = {
    "image1": (
        "figura-1-historia-del-dinero.png",
        "Figura 1. La historia del dinero en una línea",
    ),
    "image2": (
        "figura-2-oferta-acumulada-y-halvings.png",
        "Figura 2. Oferta acumulada y recompensa por bloque",
    ),
    "image3": (
        "qr-bitcoin-org.png",
        "Código QR: Introducción oficial, bitcoin.org/es",
    ),
    "image4": (
        "qr-mempool-space.png",
        "Código QR: La red en vivo, mempool.space",
    ),
    "image5": (
        "qr-semillabitcoin.png",
        "Código QR: Entrenamiento de autocustodia, semillabitcoin.com",
    ),
    "image6": (
        "qr-aantonop.png",
        "Código QR: Charlas de Andreas Antonopoulos, youtube.com/@aantonop",
    ),
}

ARCHIVOS = [
    "capitulos/00-como-usar-este-manual.md",
    "capitulos/01-datos-al-dia.md",
    "capitulos/02-capitulo-1-de-que-hablamos-cuando-hablamos-de-dinero.md",
    "capitulos/03-capitulo-2-la-era-fiduciaria-el-dinero-por-decreto.md",
    "capitulos/04-capitulo-3-el-problema-que-bitcoin-resuelve.md",
    "capitulos/05-capitulo-4-las-reglas-del-juego-21-millones-y-nada-mas.md",
    "capitulos/06-capitulo-5-poseer-bitcoin-de-verdad.md",
    "capitulos/07-capitulo-6-bitcoin-frente-a-sus-criticos.md",
    "capitulos/08-21-preguntas-sobre-bitcoin.md",
    "capitulos/09-glosario.md",
    "anexos/a-test-de-entrada-y-salida.md",
    "anexos/b-materiales-imprimibles.md",
    "anexos/c-recursos-rapidos-con-qr.md",
    "anexos/d-hojas-para-llevar.md",
]
DATOS = "capitulos/01-datos-al-dia.md"
HUELLAS = Path("scripts/huellas-texto.txt")

SUPPLY_BASE = 19_687_500
HALVING_BLOQUE = 840_000
SUBSIDIO = 3.125
TOPE = 21_000_000


def miles(n: int) -> str:
    return f"{int(n):,}".replace(",", " ")


def al_cien(n: int) -> int:
    return int((n + 50) // 100 * 100)


def suministro(altura: int) -> float:
    """Fórmula del manual: 19 687 500 + (altura − 840 000) × 3,125."""
    return SUPPLY_BASE + (altura - HALVING_BLOQUE) * SUBSIDIO


def cifras() -> dict:
    supply = suministro(ALTURA)
    drop = round((ATH_USD - PRECIO_USD) / ATH_USD * 100)
    anual = SUBSIDIO * 144 * 365
    return {
        "supply": supply,
        "supply_txt": f"{miles(int(supply))},{round((supply - int(supply)) * 1000):03d}",
        "millones": f"{supply / 1_000_000:.2f}".replace(".", ","),
        "pct": supply / TOPE * 100,
        "drop": drop,
        "precio_tabla": miles(al_cien(PRECIO_USD)),
        "altura": miles(ALTURA),
        "anual": anual,
        "anual_pct": anual / TOPE * 100,
        "bloques_halving": 1_050_000 - ALTURA,
    }


def reemplazos() -> list[tuple[str, str]]:
    c = cifras()
    return [
        ("noviembre de 2026", "diciembre de 2026"),
        (
            "≈ 63 000 USD: cerca de un 50 %",
            f"≈ {c['precio_tabla']} USD: cerca de un {c['drop']} %",
        ),
        (
            "≈ 20,11 millones de BTC (bloque ≈ 976 000)",
            f"≈ {c['millones']} millones de BTC (bloque {c['altura']})",
        ),
        ("18/11/2026", f"{CONSULTA}"),
    ]


def aplicar_reemplazos(texto: str) -> str:
    for viejo, nuevo in reemplazos():
        if viejo not in texto:
            raise SystemExit(f"No está en Datos al día el texto esperado: {viejo}")
        texto = texto.replace(viejo, nuevo)
    return texto


def revertir_reemplazos(texto: str) -> str:
    for viejo, nuevo in reversed(reemplazos()):
        texto = texto.replace(nuevo, viejo)
    return texto


def fuentes_actualizacion() -> str:
    c = cifras()
    pct = f"{c['pct']:.2f}".replace(".", ",")
    anual_pct = f"{c['anual_pct']:.2f}".replace(".", ",")
    return f"""### Fuentes de esta actualización (8 de diciembre de 2026)

Cada cifra de la tabla se contrastó el {CONSULTA} con una fuente pública. Donde el número no cambió, queda el valor del manual.

- **Precio.** [CoinGecko](https://www.coingecko.com/en/coins/bitcoin), {PRECIO_HORA} del {CONSULTA}: {miles(PRECIO_USD)} USD. Máximo histórico: {miles(ATH_USD)} USD el {ATH_FECHA}. En la tabla, ≈ {c['precio_tabla']} USD y el máximo sigue en ≈ 126 000 USD.
- **Bitcoin ya emitido.** Altura [{c['altura']} en mempool.space](https://mempool.space/) el {CONSULTA}. Con la fórmula del manual: 19 687 500 + ({c['altura']} − 840 000) × 3,125 = {c['supply_txt']} BTC, el {pct} % de 21 000 000. El 95,8 % de la tabla se mantiene; la cantidad queda en ≈ {c['millones']} millones.
- **Emisión anual.** Sin cambio. 3,125 × 144 × 365 = {miles(int(c['anual']))} BTC al año ({anual_pct} %, el ≈ 0,8 % de la tabla). El subsidio sigue en 3,125 BTC hasta el bloque 1 050 000, a {miles(c['bloques_halving'])} bloques de la altura de hoy: hacia abril de 2028 si los bloques siguen en unos 10 minutos. [Tope de 21 millones](https://github.com/bitcoin/bips/blob/master/bip-0042.mediawiki).
- **Paraguay en la minería.** Sin cambio. Sigue vigente [Global Hashrate Heatmap Update: Q4 2026](https://hashrateindex.com/blog/global-hashrate-heatmap-update-q4-2026-c/) de Hashrate Index (5/10/2026): 4,8 % y unos 45 EH/s, 4.º país. Al {CONSULTA} no hay un informe trimestral posterior.
- **ANDE y contratos.** Sin cambio en las cifras. [CriptoNoticias, 12/11/2026](https://www.criptonoticias.com/mineria/mineros-bitcoin-paraguay-deberan-aceptar-cambios-detenerse-presidente/), sobre la entrevista de Félix Sosa en Universo 970 AM el 10/11/2026. El vencimiento del 31/12/2027 y el corte de hasta 300 horas al año están en el [anexo tarifario de la ANDE (Resolución P/N.º 49238)](https://www.ande.gov.py/docs/tarifas/RP49238%20ANEXO%20Actualizacion%20de%20las%20Tarifas%20de%20Energia%20Electrica%20GCIE.pdf). No apareció después una fuente que modifique esas dos cifras.
- **Piloto con equipos incautados.** Cifras sin cambio. [ABC Color, 10/03/2026](https://www.abc.com.py/economia/2026/03/10/ande-proyecto-para-minar-bitcoin-con-equipos-decomisados-estara-en-uno-a-dos-meses/) y [12/03/2026](https://www.abc.com.py/economia/2026/03/12/ande-busca-rentabilizar-su-botin-tiene-2500-maquinas-para-bitcoin/). Al {CONSULTA} no se encontró una confirmación pública de que el piloto haya arrancado: el estado sigue a confirmar.
- **Energía de la minería.** Se mantiene el informe publicado: [Cambridge Digital Mining Industry Report, abril de 2025](https://www.jbs.cam.ac.uk/wp-content/uploads/2025/04/2025-04-cambridge-digital-mining-industry-report.pdf) (52,4 % de fuentes sostenibles; gas natural 38,2 %; encuesta a 49 empresas, cerca del 48 % del hashrate). La segunda edición no estaba publicada al {CONSULTA}. En julio de 2026 hubo un [adelanto preliminar](https://www.theenergymag.com/news/market-news/bitcoin-energy-consumption-mix-cambridge-eif) (59,4 % de fuentes bajas en carbono; la hidroeléctrica por encima del gas) que Cambridge presentó como revisable y sin el desglose por fuente: no reemplaza la cifra publicada.
- **Inflación en Paraguay.** Sin cambio: dato histórico. 11,8 % interanual en abril de 2022, según el Banco Central del Paraguay (IPC), recogido por la [Agencia IP el 3/05/2022](https://www.ip.gov.py/ip/2022/05/03/banco-central-reporta-inflacion-del-15-al-cierre-de-abril/).
"""


def unescape_md(texto: str) -> str:
    return re.sub(r"\\([.\[\]()+!=~])", r"\1", texto)


def blancos(texto: str) -> str:
    def repl(m: re.Match) -> str:
        n = len(m.group(0)) // 2
        return "`" + ("_" * n) + "`"

    return re.sub(r"(?:\\_){2,}", repl, texto)


def limpiar_encabezados(texto: str) -> str:
    texto = re.sub(r"[ \t]*\{#[^}]*\}", "", texto)

    def repl(m: re.Match) -> str:
        return f"{m.group(1)} {m.group(2).strip()}"

    return re.sub(r"^(#{1,6})\s+\*\*(.+?)\*\*\s*$", repl, texto, flags=re.M)


def promover_clase(texto: str) -> str:
    return re.sub(
        r"^\*\*(CLASE \d+ · [^*]+)\*\*\s*$",
        r"## \1",
        texto,
        flags=re.M,
    )


def arreglar_listas(texto: str) -> str:
    salida = []
    for linea in texto.split("\n"):
        m = re.match(r"^\*\*(\d+)\.\s+(.*?)\*\*(.*)$", linea)
        if m:
            linea = f"{m.group(1)}. **{m.group(2)}**{m.group(3)}"
        else:
            m = re.match(r"^\*\*(\d+)\.\*\*\s+(.*)$", linea)
            if m:
                linea = f"{m.group(1)}. {m.group(2)}"
            else:
                m = re.match(r"^(\* )+(\d+)\. (.*)$", linea)
                if m and m.group(1) == "* ":
                    linea = f"{m.group(2)}. {m.group(3)}"
                else:
                    m = re.match(r"^\* (\d+)\. (.*)$", linea)
                    if m:
                        linea = f"{m.group(1)}. {m.group(2)}"
        salida.append(linea)
    return "\n".join(salida)


def es_separador(celda: str) -> bool:
    return re.fullmatch(r":?-{3,}:?", celda.strip()) is not None


def celdas(linea: str) -> list[str]:
    partes = linea.strip().split("|")
    if partes and partes[0].strip() == "":
        partes = partes[1:]
    if partes and partes[-1].strip() == "":
        partes = partes[:-1]
    return partes


def arreglar_tablas(texto: str) -> str:
    lineas = texto.split("\n")
    salida: list[str] = []
    i = 0
    while i < len(lineas):
        if lineas[i].lstrip().startswith("|"):
            bloque = []
            while i < len(lineas) and lineas[i].lstrip().startswith("|"):
                bloque.append(lineas[i])
                i += 1
            filas = [celdas(l) for l in bloque]
            if filas and all(len(f) == 1 for f in filas):
                for fila in filas:
                    if es_separador(fila[0]):
                        continue
                    salida.append("> " + fila[0].strip())
                salida.append("")
            else:
                salida.extend(bloque)
        else:
            salida.append(lineas[i])
            i += 1
    return "\n".join(salida)


def quitar_defs_imagen(texto: str) -> str:
    texto = re.sub(r"\n?\[image\d+\]:\s*<data:image/[^>]+>", "", texto)
    return texto


def sustituir_imagenes(texto: str) -> str:
    def repl(m: re.Match) -> str:
        nombre, alt = IMAGENES[m.group(1)]
        return f"![{alt}](../imagenes/{nombre})"

    return re.sub(r"!\[\]\[(image\d+)\]", repl, texto)


def aire(texto: str) -> str:
    """Deja una línea en blanco alrededor de cada encabezado."""
    lineas = texto.split("\n")
    salida: list[str] = []
    for i, linea in enumerate(lineas):
        if linea.startswith("#") and salida and salida[-1].strip() != "":
            salida.append("")
        salida.append(linea)
        if linea.startswith("#") and i + 1 < len(lineas) and lineas[i + 1].strip() != "":
            salida.append("")
    return "\n".join(salida)


def limpiar(texto: str) -> str:
    texto = quitar_defs_imagen(texto)
    texto = sustituir_imagenes(texto)
    texto = blancos(texto)
    texto = unescape_md(texto)
    texto = limpiar_encabezados(texto)
    texto = promover_clase(texto)
    texto = re.sub(r"^─{10,}\s*$", "---", texto, flags=re.M)
    texto = arreglar_listas(texto)
    texto = arreglar_tablas(texto)
    texto = "\n".join(linea.rstrip() for linea in texto.split("\n"))
    texto = re.sub(r"\n{3,}", "\n\n", texto).strip() + "\n"
    texto = aire(texto)
    texto = re.sub(r"\n{3,}", "\n\n", texto).strip() + "\n"
    return texto


def partir_h1(texto: str) -> list[str]:
    lineas = texto.split("\n")
    indices = [i for i, linea in enumerate(lineas) if linea.startswith("# ")]
    secciones = []
    for n, inicio in enumerate(indices):
        fin = indices[n + 1] if n + 1 < len(indices) else len(lineas)
        secciones.append("\n".join(lineas[inicio:fin]).strip() + "\n")
    return secciones


def separar_clase(cuerpo: str) -> tuple[str, str]:
    m = re.search(r"\n(?=\*\*CLASE \d+ ·)", cuerpo)
    if not m:
        return cuerpo, ""
    return cuerpo[: m.start()].rstrip() + "\n", cuerpo[m.start() :].strip() + "\n"


def titulo_de(cuerpo: str) -> str:
    for linea in cuerpo.split("\n"):
        if linea.startswith("# "):
            return linea[2:].strip()
    raise SystemExit("Sección sin título")


def ancla(titulo: str) -> str:
    texto = titulo.strip().lower()
    texto = re.sub(r"[^\w\s-]", "", texto, flags=re.UNICODE)
    return re.sub(r"\s+", "-", texto)


def anclas_de(texto: str) -> set[str]:
    vistas: dict[str, int] = {}
    ids: set[str] = set()
    for linea in texto.split("\n"):
        m = re.match(r"^#{1,6}\s+(.+)$", linea)
        if not m:
            continue
        base = ancla(m.group(1))
        n = vistas.get(base, 0)
        vistas[base] = n + 1
        ids.add(base if n == 0 else f"{base}-{n}")
    return ids


def nav(desde: str, anterior: tuple[str, str] | None, siguiente: tuple[str, str] | None) -> str:
    partes = [f"[Índice]({posixpath.relpath('README.md', posixpath.dirname(desde))})"]
    if anterior:
        titulo, ruta = anterior
        partes.append(f"[Anterior: {titulo}]({posixpath.relpath(ruta, posixpath.dirname(desde))})")
    if siguiente:
        titulo, ruta = siguiente
        partes.append(f"[Siguiente: {titulo}]({posixpath.relpath(ruta, posixpath.dirname(desde))})")
    linea = " · ".join(partes)
    return f"<!-- nav -->\n{linea}\n<!-- /nav -->\n"


def envolver(ruta: str, cuerpo: str, anterior, siguiente) -> str:
    arriba = nav(ruta, anterior, siguiente)
    abajo = nav(ruta, anterior, siguiente)
    return f"{arriba}\n{cuerpo.rstrip()}\n\n---\n\n{abajo}"


def palabras_de(texto: str) -> list[str]:
    texto = re.sub(r"<!-- nav -->.*?<!-- /nav -->", " ", texto, flags=re.S)
    texto = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", texto)
    texto = re.sub(r"!\[[^\]]*\]\[[^\]]*\]", " ", texto)
    texto = re.sub(r"^\[image\d+\]:.*$", " ", texto, flags=re.M)
    texto = re.sub(r"\{#[^}]*\}", " ", texto)
    texto = re.sub(r"\\([.\[\]()+!=~_])", r"\1", texto)
    texto = texto.replace("`", " ")
    texto = re.sub(r"[#>*_|\[\]()]", " ", texto)
    return re.findall(r"\w+", texto.lower(), flags=re.UNICODE)


def cortar_fuentes(texto: str) -> str:
    marca = "\n### Fuentes de esta actualización"
    if marca in texto:
        texto = texto.split(marca, 1)[0]
    return texto


def cuerpo_comparable(ruta: str, texto: str) -> str:
    texto = re.sub(r"<!-- nav -->.*?<!-- /nav -->", "\n", texto, flags=re.S)
    texto = re.sub(r"\n---\n\s*$", "\n", texto)
    if ruta == DATOS:
        texto = cortar_fuentes(texto)
        texto = revertir_reemplazos(texto)
    return texto


def huella(palabras: list[str]) -> str:
    return hashlib.sha256("\n".join(palabras).encode("utf-8")).hexdigest()


def leer_huellas(raiz: Path) -> dict[str, str]:
    ruta = raiz / HUELLAS
    if not ruta.exists():
        return {}
    salida = {}
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        if not linea.strip() or linea.startswith("#"):
            continue
        archivo, digest = linea.split()
        salida[archivo] = digest
    return salida


def titulos_indice(indice: str) -> list[str]:
    titulos = []
    for crudo in re.findall(r"\[\*\*(.*?)\*\*\]", indice):
        texto = unescape_md(crudo)
        texto = re.sub(r"\t\d+\s*$", "", texto)
        texto = re.sub(r"\s+\d+\s*$", "", texto).strip()
        titulos.append(texto)
    return titulos


def primer_parrafo(cuerpo: str) -> str:
    lineas = cuerpo.split("\n")
    i = 0
    while i < len(lineas) and not lineas[i].startswith("# "):
        i += 1
    i += 1
    while i < len(lineas) and lineas[i].strip() == "":
        i += 1
    parrafo = []
    while i < len(lineas) and lineas[i].strip() != "":
        parrafo.append(lineas[i])
        i += 1
    return "\n".join(parrafo)


def subencabezados(cuerpo: str) -> list[str]:
    return [m.group(1).strip() for m in re.finditer(r"^##\s+(.+)$", cuerpo, flags=re.M)]


def construir_readme(portada: str, parrafo: str, piezas: list[tuple[str, str, str]]) -> str:
    lineas_portada = [l for l in portada.split("\n") if l.strip()]
    # lineas_portada[0] es el h1 ya limpio
    descripcion_portada = "\n\n".join(lineas_portada[1:])
    toc = ["## Índice", ""]
    for ruta, titulo, cuerpo in piezas:
        toc.append(f"- [{titulo}]({ruta})")
        for sub in subencabezados(cuerpo):
            toc.append(f"  - [{sub}]({ruta}#{ancla(sub)})")
    toc_txt = "\n".join(toc)
    return f"""# Bitcoin desde Cero

{descripcion_portada}

Los datos que vencen están en [Datos al día]({DATOS}), actualizados al {CONSULTA}. El resto de esta edición es el texto de la v5.

[![Licencia Creative Commons Attribution 4.0 International](https://licensebuttons.net/l/by/4.0/88x31.png)](https://creativecommons.org/licenses/by/4.0/deed.es)

{parrafo}

{toc_txt}

## Cómo citar y cómo compartir

Vaccotti, Bruno (2026). *Bitcoin desde Cero. Manual práctico de soberanía*, versión v5. <https://github.com/vaccotti/bitcoin-desde-cero>

La edición del texto es la v5 (noviembre de 2026). En esta copia, la sección «Datos al día» está actualizada al {CONSULTA}; los capítulos, las preguntas, el glosario y los anexos se publican como los escribió el autor.

Se puede compartir el enlace de este repositorio, copiar el manual e adaptarlo. La licencia pide atribuir la obra a Bruno Vaccotti, indicar si se modificó y enlazar la licencia.

## Licencia

Esta obra está bajo la licencia [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es). El texto legal completo está en [LICENSE](LICENSE).

Atribución: **Bruno Vaccotti**.
"""


def licencia() -> str:
    legal = FUENTE_CC.read_text(encoding="utf-8").strip() + "\n"
    return f"""Bitcoin desde Cero
por Bruno Vaccotti

Esta obra se comparte bajo la licencia Creative Commons Attribution 4.0
International (CC BY 4.0).

https://creativecommons.org/licenses/by/4.0/deed.es

Atribución: Bruno Vaccotti.

El texto legal completo, en inglés, sigue sin modificaciones.

========================================================================

{legal}"""


def extraer_imagenes(texto: str, raiz: Path) -> None:
    destino = raiz / "imagenes"
    destino.mkdir(parents=True, exist_ok=True)
    import base64

    halladas = set()
    for m in re.finditer(r"\[(image\d+)\]:\s*<data:image/(\w+);base64,([^>]+)>", texto):
        clave, _fmt, payload = m.group(1), m.group(2), m.group(3)
        nombre, _alt = IMAGENES[clave]
        raw = base64.b64decode(payload)
        if not raw.startswith(b"\x89PNG\r\n\x1a\n"):
            raise SystemExit(f"{clave} no es un PNG")
        (destino / nombre).write_bytes(raw)
        halladas.add(clave)
    if halladas != set(IMAGENES):
        raise SystemExit(f"Imágenes inesperadas: {halladas}")


def escribir_libro(fuente: Path, raiz: Path) -> dict[str, list[str]]:
    original = fuente.read_text(encoding="utf-8").replace("\r\n", "\n")
    extraer_imagenes(original, raiz)
    secciones = partir_h1(original)
    if len(secciones) != 16:
        raise SystemExit(f"Se esperaban 16 secciones de nivel 1 y hay {len(secciones)}")
    portada, indice, *contenido = secciones
    if len(contenido) != len(ARCHIVOS):
        raise SystemExit("El número de secciones no coincide con la lista de archivos")
    for i in range(len(contenido) - 1):
        cabeza, cola = separar_clase(contenido[i])
        if cola:
            contenido[i] = cabeza
            contenido[i + 1] = cola.rstrip() + "\n\n" + contenido[i + 1]
    limpios = [limpiar(bloque) for bloque in contenido]
    if limpios.count is None:
        pass
    datos_idx = ARCHIVOS.index(DATOS)
    antes = limpios[datos_idx]
    if antes.count("noviembre de 2026") != 2:
        raise SystemExit("La fecha de Datos al día no está donde se esperaba")
    if antes.count("18/11/2026") != 3:
        raise SystemExit("Las fechas 18/11/2026 de Datos al día no están las tres")
    limpios[datos_idx] = aplicar_reemplazos(antes).rstrip() + "\n\n" + fuentes_actualizacion()
    titulos = [titulo_de(b) for b in limpios]
    piezas = list(zip(ARCHIVOS, titulos, limpios))
    esperadas: dict[str, list[str]] = {}
    for i, (ruta, _titulo, cuerpo) in enumerate(piezas):
        anterior = (titulos[i - 1], ARCHIVOS[i - 1]) if i else None
        siguiente = (titulos[i + 1], ARCHIVOS[i + 1]) if i + 1 < len(piezas) else None
        final = envolver(ruta, cuerpo, anterior, siguiente)
        destino = raiz / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(final, encoding="utf-8")
        base = cuerpo
        if ruta == DATOS:
            base = antes
        esperadas[ruta] = palabras_de(base)
    parrafo = primer_parrafo(limpios[0])
    readme = construir_readme(limpiar(portada), parrafo, piezas)
    (raiz / "README.md").write_text(readme, encoding="utf-8")
    (raiz / "LICENSE").write_text(licencia(), encoding="utf-8")
    (raiz / ".gitignore").write_text(".DS_Store\n__pycache__/\n*.pyc\n.venv/\n", encoding="utf-8")
    workflow = raiz / ".github" / "workflows"
    workflow.mkdir(parents=True, exist_ok=True)
    (workflow / "comprobar-manual.yml").write_text(
        """name: Comprobar el manual

on:
  push:
  pull_request:

permissions:
  contents: read

jobs:
  manual:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Comprobar enlaces, imágenes y texto
        run: python3 scripts/verificar-manual.py
""",
        encoding="utf-8",
    )
    lineas = ["# sha256 de las palabras de cada sección, tras la limpieza y sin la actualización de Datos al día"]
    for ruta in ARCHIVOS:
        lineas.append(f"{ruta} {huella(esperadas[ruta])}")
    (raiz / HUELLAS).write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return esperadas


def comprobar_enlaces(raiz: Path) -> list[str]:
    errores = []
    archivos = [raiz / "README.md", raiz / "LICENSE", *[(raiz / r) for r in ARCHIVOS]]
    for archivo in archivos:
        if archivo.suffix != ".md":
            continue
        texto = archivo.read_text(encoding="utf-8")
        rel = archivo.relative_to(raiz).as_posix()
        if rel != "fuente/bitcoin-desde-cero-v5.md":
            if re.search(r"\{#", texto):
                errores.append(f"{rel}: queda un ancla {{#…}}")
            if "data:image" in texto:
                errores.append(f"{rel}: queda una imagen en base64")
            if re.search(r"!\[\]\[image\d+\]", texto):
                errores.append(f"{rel}: queda una referencia de imagen de Google Docs")
            if re.search(r"\\[)\]\[+.=!~]", texto):
                errores.append(f"{rel}: queda un escape de Google Docs")
        for m in re.finditer(r"!\[[^\]]*\]\(([^)]+)\)|\[[^\]]+\]\(([^)]+)\)", texto):
            url = m.group(1) or m.group(2)
            if url.startswith(("http://", "https://", "mailto:")):
                continue
            camino, _, frag = url.partition("#")
            if camino == "":
                destino = archivo
            else:
                destino = (archivo.parent / camino).resolve()
            try:
                destino.relative_to(raiz.resolve())
            except ValueError:
                errores.append(f"{rel}: el enlace sale del repositorio: {url}")
                continue
            if not destino.is_file():
                errores.append(f"{rel}: no existe {url}")
                continue
            if frag and destino.suffix == ".md":
                ids = anclas_de(destino.read_text(encoding="utf-8"))
                if frag not in ids:
                    errores.append(f"{rel}: el ancla #{frag} no está en {destino.relative_to(raiz)}")
    return errores


def comprobar(raiz: Path, esperadas: dict[str, list[str]] | None) -> list[str]:
    errores = comprobar_enlaces(raiz)
    publicados = {p.relative_to(raiz).as_posix() for p in (raiz / "capitulos").glob("*.md")}
    publicados |= {p.relative_to(raiz).as_posix() for p in (raiz / "anexos").glob("*.md")}
    if publicados != set(ARCHIVOS):
        errores.append(f"Archivos de sección inesperados: {sorted(publicados ^ set(ARCHIVOS))}")
    imagenes = {p.name for p in (raiz / "imagenes").glob("*")}
    if imagenes != {nombre for nombre, _alt in IMAGENES.values()}:
        errores.append(f"Imágenes inesperadas: {sorted(imagenes)}")
    for nombre in imagenes:
        raw = (raiz / "imagenes" / nombre).read_bytes()
        if not raw.startswith(b"\x89PNG\r\n\x1a\n"):
            errores.append(f"imagenes/{nombre} no es un PNG")
    datos = (raiz / DATOS).read_text(encoding="utf-8")
    if "actualizado a diciembre de 2026" not in datos:
        errores.append("Datos al día no está fechado en diciembre de 2026")
    if "noviembre de 2026" in datos:
        errores.append("Datos al día todavía dice noviembre de 2026")
    if "63 000" in datos or "20,11" in datos or "976 000" in datos:
        errores.append("Datos al día conserva una cifra ya reemplazada")
    c = cifras()
    for pieza in (c["precio_tabla"], c["millones"], c["altura"], "Fuentes de esta actualización"):
        if pieza not in datos:
            errores.append(f"Datos al día no incluye {pieza}")
    cap4 = next(raiz.glob("capitulos/05-capitulo-4-*.md")).read_text(encoding="utf-8")
    if "20,11" not in cap4 or "noviembre de 2026" not in cap4:
        errores.append("El capítulo 4 perdió la remisión original a noviembre de 2026")
    cap5 = next(raiz.glob("capitulos/06-capitulo-5-*.md")).read_text(encoding="utf-8")
    if "ANDE" not in cap5:
        errores.append("El capítulo 5 perdió la mención de la ANDE")
    readme = (raiz / "README.md").read_text(encoding="utf-8")
    for necesario in (
        "Bitcoin desde Cero",
        "Manual práctico de soberanía",
        "Bruno Vaccotti · v5 · noviembre de 2026",
        "licensebuttons.net/l/by/4.0",
        "CC BY 4.0",
        "Bruno Vaccotti",
    ):
        if necesario not in readme:
            errores.append(f"Al README le falta: {necesario}")
    parrafo = primer_parrafo(
        re.sub(r"<!-- nav -->.*?<!-- /nav -->", "", (raiz / ARCHIVOS[0]).read_text(encoding="utf-8"), flags=re.S)
    )
    if parrafo not in readme:
        errores.append("El párrafo de presentación del README no es el del manual")
    licencia_txt = (raiz / "LICENSE").read_text(encoding="utf-8")
    for necesario in (
        "Bruno Vaccotti",
        "Attribution 4.0 International",
        "Section 2 -- Scope.",
        "Licensed Material",
        "Creative Commons",
    ):
        if necesario not in licencia_txt:
            errores.append(f"A la licencia le falta: {necesario}")
    guardadas = leer_huellas(raiz)
    for ruta in ARCHIVOS:
        texto = (raiz / ruta).read_text(encoding="utf-8")
        palabras = palabras_de(cuerpo_comparable(ruta, texto))
        if esperadas is not None and palabras != esperadas[ruta]:
            errores.append(diferencia(ruta, esperadas[ruta], palabras))
        digest = huella(palabras)
        if ruta in guardadas and guardadas[ruta] != digest:
            errores.append(f"{ruta}: la huella del texto no coincide")
        elif esperadas is None and ruta not in guardadas:
            errores.append(f"{ruta}: no hay huella guardada")
    return errores


def diferencia(ruta: str, esperadas: list[str], reales: list[str]) -> str:
    import difflib

    diff = list(
        difflib.unified_diff(
            esperadas,
            reales,
            fromfile="fuente",
            tofile=ruta,
            lineterm="",
            n=2,
        )
    )
    muestra = "\n".join(diff[:80])
    return f"{ruta}: el texto no reproduce la fuente\n{muestra}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fuente", type=Path, help="Export original de Google Docs")
    parser.add_argument("--escribir", action="store_true", help="Regenerar el libro")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    raiz = args.root
    esperadas = None
    c = cifras()
    if abs(c["supply"] - 20_122_846.875) > 1e-9:
        raise SystemExit(f"Suministro inesperado: {c['supply']}")
    if c["drop"] != 63 or c["precio_tabla"] != "46 800":
        raise SystemExit(f"Precio inesperado: {c}")
    if args.escribir:
        if not args.fuente:
            raise SystemExit("--escribir necesita --fuente")
        esperadas = escribir_libro(args.fuente, raiz)
        print("Libro escrito.")
    elif args.fuente:
        original = args.fuente.read_text(encoding="utf-8")
        secciones = partir_h1(original)
        _portada, _indice, *contenido = secciones
        for i in range(len(contenido) - 1):
            cabeza, cola = separar_clase(contenido[i])
            if cola:
                contenido[i] = cabeza
                contenido[i + 1] = cola.rstrip() + "\n\n" + contenido[i + 1]
        esperadas = {ruta: palabras_de(limpiar(bloque)) for ruta, bloque in zip(ARCHIVOS, contenido)}
    errores = comprobar(raiz, esperadas)
    if errores:
        print("\n".join(errores))
        print(f"\n{len(errores)} problema(s).")
        return 1
    print("Comprobación correcta: texto, enlaces relativos e imágenes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
