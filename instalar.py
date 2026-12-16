"""
ZEU$ — instalador.

Roda isso uma vez depois de clonar o repositório. Ele:
1) confere/instala as bibliotecas Python que os projetos usam;
2) gera (ou reaproveita) o token da ZEU$ API;
3) mostra a telinha de "acesso liberado".

Depois disso é só usar: python zeu.py (terminal), python zeu_api.py
(API), python banco_server.py (ZEU$ BANK) e python zeu_live_server.py
(ZEU$ AO-VIVO) — cada um numa janela, quando precisar dele.
"""

import json
import subprocess
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
API_CONFIG = BASE_DIR / "zeu_api_config.json"

VERDE = "\033[92m"
BRANCO = "\033[97m"
CINZA = "\033[90m"
RESET = "\033[0m"

BIBLIOTECAS = [
    "aiohttp", "aiortc", "opencv-python", "sounddevice", "numpy"
]


def dizer(texto, cor=BRANCO, pausa=0.0):
    print(cor + texto + RESET)
    if pausa:
        time.sleep(pausa)


def banner(texto):
    largura = max(len(linha) for linha in texto.splitlines()) + 4
    dizer("#" * largura, VERDE)
    for linha in texto.splitlines():
        dizer(linha, VERDE)
    dizer("#" * largura, VERDE)


def instalar_bibliotecas():
    dizer("\nConferindo bibliotecas...", CINZA)

    for nome in BIBLIOTECAS:
        resultado = subprocess.run(
            [sys.executable, "-m", "pip", "install", "--quiet", nome],
            capture_output=True
        )

        if resultado.returncode != 0:
            # Linux mais novo (Debian/Ubuntu) bloqueia pip fora de venv;
            # essa flag libera instalar mesmo assim.
            resultado = subprocess.run(
                [
                    sys.executable, "-m", "pip", "install", "--quiet",
                    "--break-system-packages", nome
                ],
                capture_output=True
            )

        if resultado.returncode == 0:
            dizer(f"  [ok] {nome}", VERDE)
        else:
            dizer(f"  [falhou] {nome} — instale manualmente depois", CINZA)


def gerar_token():
    if API_CONFIG.exists():
        try:
            dados = json.loads(API_CONFIG.read_text(encoding="utf-8"))
            if dados.get("token"):
                return dados["token"], False
        except (OSError, json.JSONDecodeError):
            pass

    import secrets
    token = secrets.token_urlsafe(24)
    API_CONFIG.write_text(
        json.dumps({"token": token}, indent=2), encoding="utf-8"
    )
    return token, True


def main():
    banner("ZEU$ API")

    token, novo = gerar_token()

    dizer(
        "\nInforme: " + CINZA + "◇" + RESET + VERDE + token + RESET +
        CINZA + "◇" + RESET
    )
    dizer(
        "(guarde esse token; é ele que autoriza as chamadas na ZEU$ API)",
        CINZA
    )

    instalar_bibliotecas()

    time.sleep(0.6)
    print()
    dizer(
        "2ª parte: " + CINZA + "◇■□■□■□" + RESET + VERDE +
        " Acesso liberado " + RESET + CINZA + "■□■□■□◇" + RESET
    )

    print()
    dizer("Pronto! Agora você pode rodar:", BRANCO)
    dizer("  python zeu.py              -> terminal ZEU$", BRANCO)
    dizer("  python zeu_api.py          -> ZEU$ API (usa o token acima)", BRANCO)
    dizer("  python banco_server.py     -> site do ZEU$ BANK", BRANCO)
    dizer("  python zeu_live_server.py  -> servidor do ZEU$ AO-VIVO", BRANCO)


if __name__ == "__main__":
    main()
