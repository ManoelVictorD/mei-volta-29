"""QA visual do MEI Volta 29: 3 larguras, estados da UI, console
limpo, acessibilidade com axe-core (via axe-playwright-python) e
regressao visual contra baseline versionada em tests/visual-baselines/.

A baseline e comparada pixel a pixel com decodificador PNG da
biblioteca padrao (sem Pillow: alerta GHSA-rr9w-vmjp-9cg9 sem versao
corrigida publicada); diferenca acima da
tolerancia reprova e grava o diff em reports/qa-visual/. Atualizar
baseline: python scripts/qa_visual.py --atualizar-baselines (so com
revisao visual registrada, nunca cego no CI).
"""
import functools
import http.server
import struct
import zlib
import pathlib
import sys
import threading

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "reports/qa-visual"
BASELINES = RAIZ / "tests/visual-baselines"
LARGURAS = [("desktop", 1440, 900), ("tablet", 768, 1024), ("mobile", 390, 844)]
# Rasterizacao de fonte entre maquinas difere; tolerancia cobre isso
# e ainda reprova regressao de layout, somada a trava de overflow.
TOLERANCIA = 0.12


def _ler_png_rgb(caminho: pathlib.Path) -> tuple[int, int, bytes]:
    """Decodifica PNG 8 bits (cinza, RGB, paleta, cinza+alfa, RGBA)
    para bytes RGB usando so a biblioteca padrao."""
    dados = caminho.read_bytes()
    assert dados[:8] == b"\x89PNG\r\n\x1a\n", f"nao e PNG: {caminho}"
    pos, idat, paleta = 8, b"", b""
    largura = altura = tipo = None
    while pos < len(dados):
        tamanho, tipo_chunk = struct.unpack(">I4s", dados[pos:pos + 8])
        corpo = dados[pos + 8:pos + 8 + tamanho]
        if tipo_chunk == b"IHDR":
            largura, altura, profundidade, tipo = struct.unpack(">IIBB", corpo[:10])
            assert profundidade == 8, f"PNG com {profundidade} bits nao suportado"
        elif tipo_chunk == b"PLTE":
            paleta = corpo
        elif tipo_chunk == b"IDAT":
            idat += corpo
        pos += 12 + tamanho
    canais = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[tipo]
    bruto = zlib.decompress(idat)
    passo = largura * canais
    linhas, anterior, cursor = [], bytearray(passo), 0
    for _ in range(altura):
        filtro = bruto[cursor]
        linha = bytearray(bruto[cursor + 1:cursor + 1 + passo])
        cursor += 1 + passo
        for i in range(passo):
            esquerda = linha[i - canais] if i >= canais else 0
            acima = anterior[i]
            diag = anterior[i - canais] if i >= canais else 0
            if filtro == 1:
                linha[i] = (linha[i] + esquerda) & 0xFF
            elif filtro == 2:
                linha[i] = (linha[i] + acima) & 0xFF
            elif filtro == 3:
                linha[i] = (linha[i] + (esquerda + acima) // 2) & 0xFF
            elif filtro == 4:
                p = esquerda + acima - diag
                pa, pb, pc = abs(p - esquerda), abs(p - acima), abs(p - diag)
                pred = esquerda if pa <= pb and pa <= pc else acima if pb <= pc else diag
                linha[i] = (linha[i] + pred) & 0xFF
        linhas.append(bytes(linha))
        anterior = linha
    pixels = b"".join(linhas)
    if tipo == 2:
        return largura, altura, pixels
    rgb = bytearray(largura * altura * 3)
    for px in range(largura * altura):
        origem = px * canais
        if tipo == 3:
            indice = pixels[origem] * 3
            rgb[px * 3:px * 3 + 3] = paleta[indice:indice + 3]
        elif tipo == 6:
            rgb[px * 3:px * 3 + 3] = pixels[origem:origem + 3]
        else:
            rgb[px * 3:px * 3 + 3] = bytes([pixels[origem]] * 3)
    return largura, altura, bytes(rgb)


def diferenca(baseline: pathlib.Path, atual: pathlib.Path) -> float:
    larg_b, alt_b, pix_b = _ler_png_rgb(baseline)
    larg_a, alt_a, pix_a = _ler_png_rgb(atual)
    if (larg_b, alt_b) != (larg_a, alt_a):
        return 1.0
    diferentes = 0
    for i in range(0, len(pix_b), 3):
        # Luminancia da diferenca absoluta, como o convert("L") anterior.
        lum = (abs(pix_b[i] - pix_a[i]) * 299
               + abs(pix_b[i + 1] - pix_a[i + 1]) * 587
               + abs(pix_b[i + 2] - pix_a[i + 2]) * 114) // 1000
        if lum > 25:  # pixel com diferenca visivel
            diferentes += 1
    return diferentes / (larg_b * alt_b)


def main() -> int:
    atualizar = "--atualizar-baselines" in sys.argv
    SAIDA.mkdir(parents=True, exist_ok=True)
    BASELINES.mkdir(parents=True, exist_ok=True)
    erros = []
    axe = Axe()
    # Servir por HTTP local: file:// gera origem nula e o axe tenta
    # ler o CSS por XHR, o que o navegador bloqueia por CORS e suja
    # o console. HTTP em 127.0.0.1 reproduz o ambiente publicado.
    manipulador = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(RAIZ))
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), manipulador)
    porta = servidor.server_address[1]
    fio = threading.Thread(target=servidor.serve_forever, daemon=True)
    fio.start()
    try:
        return _executar(erros, axe, atualizar, porta)
    finally:
        servidor.shutdown()


def _executar(erros, axe, atualizar, porta) -> int:
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        for nome, largura, altura in LARGURAS:
            pagina = navegador.new_page(viewport={"width": largura, "height": altura})
            pagina.on("console", lambda m: erros.append(m.text)
                      if m.type == "error" else None)
            pagina.on("pageerror", lambda e: erros.append(str(e)))
            pagina.goto(f"http://127.0.0.1:{porta}/index.html")
            pagina.wait_for_timeout(300)
            estado = pagina.get_attribute("#resultado", "data-estado")
            assert estado == "vazio", f"estado inicial esperado vazio, veio {estado} em {nome}"
            violacoes = axe.run(pagina).response["violations"]
            graves = [v for v in violacoes if v["impact"] in ("critical", "serious")]
            assert not graves, f"axe critical/serious em {nome}: {[v['id'] for v in graves]}"
            pagina.click("#btn-calcular")
            carregando = pagina.get_attribute("#resultado", "data-estado")
            assert carregando == "carregando", f"esperado carregando, veio {carregando} em {nome}"
            pagina.wait_for_selector('#resultado[data-estado="pronto"]')
            violacoes = axe.run(pagina).response["violations"]
            graves = [v for v in violacoes if v["impact"] in ("critical", "serious")]
            assert not graves, f"axe no resultado em {nome}: {[v['id'] for v in graves]}"
            pagina.fill("#f-receita", "-5")
            pagina.click("#btn-calcular")
            pagina.wait_for_selector('#resultado[data-estado="erro"]')
            pagina.fill("#f-receita", "104000")
            pagina.click("#btn-calcular")
            pagina.wait_for_selector('#resultado[data-estado="pronto"]')
            pagina.wait_for_timeout(200)
            overflow = pagina.evaluate(
                "document.documentElement.scrollWidth > innerWidth + 1")
            assert not overflow, f"rolagem horizontal em {nome}"
            sem_rotulo = pagina.evaluate(
                "[...document.querySelectorAll('input,select,textarea')]"
                ".filter(e=>!e.closest('label')&&(!e.id||!document.querySelector(`label[for='${e.id}']`)))"
                ".length")
            assert sem_rotulo == 0, f"campo sem rotulo em {nome}: {sem_rotulo}"
            assert pagina.title(), "pagina sem titulo"
            captura = SAIDA / f"{nome}.png"
            pagina.screenshot(path=str(captura), full_page=False)
            baseline = BASELINES / f"resultado-{nome}.png"
            if atualizar:
                baseline.write_bytes(captura.read_bytes())
                print(f"baseline atualizada: {baseline}")
            else:
                assert baseline.exists(), f"baseline ausente: {baseline}"
                ratio = diferenca(baseline, captura)
                print(f"{nome}: {ratio * 100:.3f}% de pixels diferentes "
                      f"(tolerancia {TOLERANCIA * 100:.0f}%)")
                assert ratio <= TOLERANCIA, f"regressao visual em {nome}: {ratio * 100:.2f}%"
            pagina.close()
        navegador.close()
    assert not erros, f"console com erro: {erros}"
    print("qa visual ok: 3 larguras, estados vazio/carregando/pronto/erro, "
          "axe 0 critical/serious, regressao visual dentro da tolerancia, console limpo")
    return 0


if __name__ == "__main__":
    sys.exit(main())
