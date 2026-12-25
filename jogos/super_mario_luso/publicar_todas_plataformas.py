"""Compila e publica o Super Mário Luso 2D para Web, Windows, Linux e macOS."""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import struct
import subprocess
import sys

RAIZ_JOGO = Path(__file__).resolve().parent
FONTE_LUSO = RAIZ_JOGO / "super_mario_luso_2d.luso"
DESTINO_SITE = Path(r"c:\Users\JPara\Desktop\lusocodigo.github.io\jogos\super-mario-luso")
PASTA_DOWNLOADS = DESTINO_SITE / "downloads"
ICONE_ORIGEM = Path(r"c:\Users\JPara\Desktop\lusocodigo.github.io\assets\mario_luso_icone.png")
URL_BASE_DOWNLOADS = "https://lusocodigo.org/jogos/super-mario-luso/downloads"


def executar(cmd: list[str]) -> None:
    print("+", " ".join(cmd))
    res = subprocess.run(cmd, check=False)
    if res.returncode != 0:
        raise SystemExit(res.returncode)


def sha256_ficheiro(caminho: Path) -> str:
    h = hashlib.sha256()
    with caminho.open("rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()


def gerar_icones_lusocodigo(pasta: Path) -> tuple[Path, Path]:
    png_dest = pasta / "mario_luso.png"
    ico_dest = pasta / "mario_luso.ico"
    shutil.copy2(ICONE_ORIGEM, png_dest)
    png_bytes = png_dest.read_bytes()
    larg, alt = struct.unpack(">II", png_bytes[16:24])
    w_byte = 0 if larg >= 256 else larg
    h_byte = 0 if alt >= 256 else alt
    cabecalho = struct.pack("<HHH", 0, 1, 1)
    entrada = struct.pack("<BBBBHHII", w_byte, h_byte, 0, 0, 1, 32, len(png_bytes), 22)
    ico_dest.write_bytes(cabecalho + entrada + png_bytes)
    return ico_dest, png_dest


def aplicar_patch_html_web(caminho_html: Path, versao: str) -> None:
    txt = caminho_html.read_text(encoding="utf-8")
    txt = txt.replace(
        "<title>Super Mario Luso 2D</title>",
        "<title>Super Mário Luso 2D — LusoCódigo (.luso)</title>\n"
        "  <link rel=\"icon\" type=\"image/png\" href=\"../../favicon.png\" />",
    )
    txt = txt.replace(
        "button:hover { background: #14b8a6; }",
        "button:hover { background: #14b8a6; }\n"
        "    a.link-topo { color: #94a3b8; text-decoration: none; font-size: 0.9rem; font-weight: 500; "
        "padding: 6px 10px; border: 1px solid #334155; border-radius: 6px; }\n"
        "    a.link-topo:hover { color: #e2e8f0; border-color: #64748b; }\n"
        "    button.btn-atualizar { background: #1e293b; border: 1px solid #475569; }\n"
        "    button.btn-atualizar:hover { background: #334155; }",
    )
    cabecalho_antigo = (
        "<header>\n"
        "    <h1>Super Mario Luso 2D</h1>\n"
        "    <button id=\"btn-reiniciar\" type=\"button\">Reiniciar</button>\n"
        "    <button id=\"btn-controlos\" type=\"button\" style=\"display:none;background:#334155;\">Controlos</button>\n"
        "  </header>"
    )
    if cabecalho_antigo not in txt:
        raise RuntimeError("Cabeçalho esperado não encontrado em index.html")
    cabecalho_novo = (
        "<header>\n"
        "    <a class=\"link-topo\" href=\"/programas/\">← Programas Web</a>\n"
        "    <h1>Super Mário Luso 2D</h1>\n"
        "    <button id=\"btn-reiniciar\" type=\"button\">Reiniciar</button>\n"
        "    <button id=\"btn-atualizar\" class=\"btn-atualizar\" type=\"button\" "
        f"title=\"Versão instalada: {versao}\">Atualizar</button>\n"
        "    <button id=\"btn-controlos\" type=\"button\" style=\"display:none;background:#334155;\">Controlos</button>\n"
        "    <a class=\"link-topo\" href=\"https://github.com/lusocodigo/programas-exemplo/blob/main/"
        "jogos/super_mario_luso/super_mario_luso_2d.luso\" target=\"_blank\" rel=\"noopener\">Ver código .luso</a>\n"
        "  </header>"
    )
    txt = txt.replace(cabecalho_antigo, cabecalho_novo)

    script_atualizar = (
        "\n  <script>\n"
        "    (function () {\n"
        f"      const versaoLocal = {json.dumps(versao)};\n"
        "      const btnAt = document.getElementById(\"btn-atualizar\");\n"
        "      if (!btnAt) return;\n"
        "      btnAt.addEventListener(\"click\", async function () {\n"
        "        btnAt.textContent = \"A verificar...\";\n"
        "        try {\n"
        "          const resp = await fetch(\"./downloads/versao.json?t=\" + Date.now(), { cache: \"no-store\" });\n"
        "          if (resp.ok) {\n"
        "            const dados = await resp.json();\n"
        "            if (dados && dados.versao && dados.versao !== versaoLocal) {\n"
        "              window.location.href = window.location.pathname + \"?v=\" + encodeURIComponent(dados.versao);\n"
        "              return;\n"
        "            }\n"
        "          }\n"
        "          window.location.reload();\n"
        "        } catch (_) {\n"
        "          window.location.reload();\n"
        "        }\n"
        "      });\n"
        "    })();\n"
        "  </script>\n"
        "</body>"
    )
    txt = txt.replace("</body>", script_atualizar)
    caminho_html.write_text(txt, encoding="utf-8")


def main() -> int:
    PASTA_DOWNLOADS.mkdir(parents=True, exist_ok=True)
    versao = datetime.now(timezone.utc).strftime("v1.0-%Y%m%d-%H%M")

    executar(["lusocodigo", "verificar", str(FONTE_LUSO)])

    html_saida = DESTINO_SITE / "index.html"
    win_saida = PASTA_DOWNLOADS / "super_mario_luso_windows.exe"
    lin_saida = PASTA_DOWNLOADS / "super_mario_luso_linux"
    mac_saida = PASTA_DOWNLOADS / "super_mario_luso_macos"

    executar(["lusocodigo", "compilar", str(FONTE_LUSO), "formato", "executavel_web", "saida", str(html_saida)])
    aplicar_patch_html_web(html_saida, versao)

    executar(["lusocodigo", "compilar", str(FONTE_LUSO), "formato", "executavel_windows", "saida", str(win_saida)])
    executar(["lusocodigo", "compilar", str(FONTE_LUSO), "formato", "executavel_linux", "saida", str(lin_saida)])
    executar(["lusocodigo", "compilar", str(FONTE_LUSO), "formato", "executavel_macos", "saida", str(mac_saida)])
    ico_saida, png_saida = gerar_icones_lusocodigo(PASTA_DOWNLOADS)

    manifesto = {
        "jogo": "Super Mário Luso 2D",
        "versao": versao,
        "publicado_em_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "web_url": "https://lusocodigo.org/jogos/super-mario-luso/",
        "url_web_standalone": "https://lusocodigo.org/jogos/super-mario-luso/index.html",
        "icone_ico": f"{URL_BASE_DOWNLOADS}/{ico_saida.name}",
        "icone_png": f"{URL_BASE_DOWNLOADS}/{png_saida.name}",
        "plataformas": {
            "windows": {
                "ficheiro": win_saida.name,
                "url": f"{URL_BASE_DOWNLOADS}/{win_saida.name}",
                "tamanho": win_saida.stat().st_size,
                "sha256": sha256_ficheiro(win_saida),
            },
            "linux": {
                "ficheiro": lin_saida.name,
                "url": f"{URL_BASE_DOWNLOADS}/{lin_saida.name}",
                "tamanho": lin_saida.stat().st_size,
                "sha256": sha256_ficheiro(lin_saida),
            },
            "macos": {
                "ficheiro": mac_saida.name,
                "url": f"{URL_BASE_DOWNLOADS}/{mac_saida.name}",
                "tamanho": mac_saida.stat().st_size,
                "sha256": sha256_ficheiro(mac_saida),
            },
        },
    }
    (PASTA_DOWNLOADS / "versao.json").write_text(
        json.dumps(manifesto, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"PUBLICACAO_LOCAL_OK versao={versao}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
