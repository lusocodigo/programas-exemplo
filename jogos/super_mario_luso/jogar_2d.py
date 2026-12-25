#!/usr/bin/env python3
"""Janela gráfica 2D em tempo real para o jogo Super Mário Luso.

Toda a física, colisões, inimigos e regras de jogo são executados pelo
executável nativo compilado a partir de ``motor_2d.luso`` em LusoCódigo.
"""

from __future__ import annotations

import os
import platform
import subprocess
import sys
import tkinter as tk
from pathlib import Path

PASTA_JOGO = Path(__file__).resolve().parent
FONTE_MOTOR = PASTA_JOGO / "motor_2d.luso"
SISTEMA = platform.system()
BINARIO_MOTOR = PASTA_JOGO / ("motor_2d.exe" if SISTEMA == "Windows" else "motor_2d")

ESCALA = 3
BLOCO_PX = 16 * ESCALA  # 48 px por bloco
LARGURA_JANELA = 960    # 20 blocos visíveis em largura
ALTURA_MUNDO = 12 * BLOCO_PX  # 576 px
ALTURA_HUD = 44
ALTURA_RODAPE = 28
ALTURA_TOTAL = ALTURA_HUD + ALTURA_MUNDO + ALTURA_RODAPE


def garantir_motor_compilado() -> Path:
    """Compila ``motor_2d.luso`` se o binário não existir ou estiver desatualizado."""
    precisa_compilar = (
        not BINARIO_MOTOR.exists()
        or FONTE_MOTOR.stat().st_mtime > BINARIO_MOTOR.stat().st_mtime
    )
    if not precisa_compilar:
        return BINARIO_MOTOR

    formato = "executavel_windows" if SISTEMA == "Windows" else "executavel_linux"
    if SISTEMA == "Darwin":
        formato = "executavel_macos"

    comando = [
        "lusocodigo",
        "compilar",
        str(FONTE_MOTOR),
        "arquitetura",
        "x86_64",
        "formato",
        formato,
        "saida",
        str(BINARIO_MOTOR),
    ]
    resultado = subprocess.run(comando, capture_output=True, text=True, check=False)
    if resultado.returncode != 0:
        raise RuntimeError(
            f"Falha ao compilar motor_2d.luso:\n{resultado.stdout}\n{resultado.stderr}"
        )
    if SISTEMA != "Windows":
        os.chmod(BINARIO_MOTOR, 0o755)
    return BINARIO_MOTOR


class JanelaSuperMario2D:
    """Interface gráfica 2D em ``tkinter`` ligada ao motor nativo LusoCódigo."""

    def __init__(self, teste_auto: bool = False) -> None:
        self.teste_auto = teste_auto
        self.binario = garantir_motor_compilado()

        self.processo = subprocess.Popen(
            [str(self.binario)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
        )

        self.mapa: list[list[int]] = [[0] * 60 for _ in range(12)]
        self.estado: dict[str, object] = {
            "x": 32,
            "y": 146,
            "vx": 0,
            "vy": 0,
            "dir": 1,
            "grande": False,
            "invencivel": 0,
            "vidas": 3,
            "moedas": 0,
            "pontos": 0,
            "vitoria": False,
            "fim_jogo": False,
            "cog_ativo": False,
            "cog_x": 0,
            "cog_y": 0,
            "mensagem": "",
        }
        self.inimigos: list[tuple[bool, int, int, int]] = []
        self.teclas: set[str] = set()
        self.reset_pedido = False
        self.fotograma = 0
        self.camara_x = 0

        self.raiz = tk.Tk()
        self.raiz.title("Super Mário Luso — Ambiente 2D (Motor Nativo LusoCódigo)")
        self.raiz.resizable(False, False)
        self.raiz.protocol("WM_DELETE_WINDOW", self.encerrar)

        self.tela = tk.Canvas(
            self.raiz,
            width=LARGURA_JANELA,
            height=ALTURA_TOTAL,
            bg="#5C94FC",
            highlightthickness=0,
        )
        self.tela.pack()

        self.raiz.bind("<KeyPress>", self._ao_premir_tecla)
        self.raiz.bind("<KeyRelease>", self._ao_largar_tecla)

        self._ler_fotograma_motor()

    def _ao_premir_tecla(self, evento: tk.Event[tk.Misc]) -> None:
        simbolo = evento.keysym.lower()
        self.teclas.add(simbolo)
        if simbolo == "r":
            self.reset_pedido = True
        elif simbolo == "escape":
            self.encerrar()

    def _ao_largar_tecla(self, evento: tk.Event[tk.Misc]) -> None:
        self.teclas.discard(evento.keysym.lower())

    def _ler_fotograma_motor(self) -> bool:
        assert self.processo.stdout is not None
        while True:
            linha = self.processo.stdout.readline()
            if not linha:
                return False
            linha = linha.rstrip("\r\n")
            if linha == "END":
                return True
            if linha.startswith("R:"):
                partes = linha.split(":", 2)
                if len(partes) == 3:
                    by = int(partes[1])
                    self.mapa[by] = [int(ch) for ch in partes[2]]
            elif linha.startswith("B:"):
                _, bx_s, by_s, cod_s = linha.split(":", 3)
                self.mapa[int(by_s)][int(bx_s)] = int(cod_s)
            elif linha.startswith("S:"):
                partes = linha.split(":", 16)
                if len(partes) >= 17:
                    self.estado = {
                        "x": int(partes[1]),
                        "y": int(partes[2]),
                        "vx": int(partes[3]),
                        "vy": int(partes[4]),
                        "dir": int(partes[5]),
                        "grande": partes[6] == "1",
                        "invencivel": int(partes[7]),
                        "vidas": int(partes[8]),
                        "moedas": int(partes[9]),
                        "pontos": int(partes[10]),
                        "vitoria": partes[11] == "1",
                        "fim_jogo": partes[12] == "1",
                        "cog_ativo": partes[13] == "1",
                        "cog_x": int(partes[14]),
                        "cog_y": int(partes[15]),
                        "mensagem": partes[16],
                    }
            elif linha.startswith("E:"):
                conteudo = linha[2:]
                novos: list[tuple[bool, int, int, int]] = []
                if conteudo:
                    for item in conteudo.split(";"):
                        v, x, y, vx = item.split(",")
                        novos.append((v == "1", int(x), int(y), int(vx)))
                self.inimigos = novos

    def _enviar_comandos(self) -> None:
        assert self.processo.stdin is not None
        if self.teste_auto:
            esq = "0"
            dir_ = "1"
            saltar = "1" if 4 <= self.fotograma <= 10 else "0"
            rst = "0"
        else:
            esq = "1" if ("left" in self.teclas or "a" in self.teclas) else "0"
            dir_ = "1" if ("right" in self.teclas or "d" in self.teclas) else "0"
            saltar = (
                "1"
                if ("up" in self.teclas or "w" in self.teclas or "space" in self.teclas)
                else "0"
            )
            rst = "1" if self.reset_pedido else "0"
            self.reset_pedido = False

        self.processo.stdin.write(f"{esq}{dir_}{saltar}{rst}\n")
        self.processo.stdin.flush()

    def _desenhar_fundo(self) -> None:
        self.tela.create_rectangle(
            0, ALTURA_HUD, LARGURA_JANELA, ALTURA_HUD + ALTURA_MUNDO,
            fill="#5C94FC", outline=""
        )

        # Colinas distantes com paralaxe suave.
        desloc_colina = int(self.camara_x * 0.35) % 420
        base_y = ALTURA_HUD + 10 * BLOCO_PX
        for i in range(-1, 4):
            cx = i * 420 - desloc_colina
            self.tela.create_oval(
                cx + 20, base_y - 95, cx + 220, base_y + 95,
                fill="#2E8B57", outline="#1E6B42", width=2
            )
            self.tela.create_oval(
                cx + 220, base_y - 65, cx + 360, base_y + 65,
                fill="#3CB371", outline="#2E8B57", width=2
            )

        # Nuvens com paralaxe mais lenta.
        desloc_nuvem = int(self.camara_x * 0.2) % 340
        for i in range(-1, 4):
            nx = i * 340 - desloc_nuvem + 40
            ny = ALTURA_HUD + 54 + (i % 2) * 32
            self.tela.create_oval(nx, ny + 12, nx + 48, ny + 44, fill="#FFFFFF", outline="")
            self.tela.create_oval(nx + 20, ny, nx + 74, ny + 44, fill="#FFFFFF", outline="")
            self.tela.create_oval(nx + 48, ny + 12, nx + 96, ny + 44, fill="#FFFFFF", outline="")

    def _desenhar_bloco(self, bx: int, by: int, codigo: int) -> None:
        sx = bx * BLOCO_PX - self.camara_x
        sy = ALTURA_HUD + by * BLOCO_PX
        if sx + BLOCO_PX < 0 or sx > LARGURA_JANELA:
            return

        if codigo == 1:  # Chão
            self.tela.create_rectangle(sx, sy, sx + BLOCO_PX, sy + BLOCO_PX, fill="#C84C0C", outline="#682000", width=2)
            self.tela.create_rectangle(sx, sy, sx + BLOCO_PX, sy + 9, fill="#E07030", outline="")
            self.tela.create_line(sx + 16, sy + 9, sx + 16, sy + BLOCO_PX, fill="#682000", width=2)
            self.tela.create_line(sx + 32, sy + 9, sx + 32, sy + BLOCO_PX, fill="#682000", width=2)
        elif codigo == 2:  # Tijolo
            self.tela.create_rectangle(sx, sy, sx + BLOCO_PX, sy + BLOCO_PX, fill="#B84010", outline="#581800", width=2)
            self.tela.create_line(sx, sy + 16, sx + BLOCO_PX, sy + 16, fill="#581800", width=2)
            self.tela.create_line(sx, sy + 32, sx + BLOCO_PX, sy + 32, fill="#581800", width=2)
            self.tela.create_line(sx + 24, sy, sx + 24, sy + 16, fill="#581800", width=2)
            self.tela.create_line(sx + 12, sy + 16, sx + 12, sy + 32, fill="#581800", width=2)
            self.tela.create_line(sx + 36, sy + 16, sx + 36, sy + 32, fill="#581800", width=2)
        elif codigo in (3, 9):  # Bloco ?
            cor = "#F8B800" if (self.fotograma // 6) % 2 == 0 else "#FCE040"
            self.tela.create_rectangle(sx, sy, sx + BLOCO_PX, sy + BLOCO_PX, fill=cor, outline="#784000", width=2)
            self.tela.create_text(sx + BLOCO_PX // 2, sy + BLOCO_PX // 2, text="?", fill="#582800", font=("Arial", 20, "bold"))
        elif codigo == 4:  # Bloco usado
            self.tela.create_rectangle(sx, sy, sx + BLOCO_PX, sy + BLOCO_PX, fill="#8C6239", outline="#483018", width=2)
            self.tela.create_oval(sx + 6, sy + 6, sx + 11, sy + 11, fill="#483018", outline="")
            self.tela.create_oval(sx + BLOCO_PX - 11, sy + 6, sx + BLOCO_PX - 6, sy + 11, fill="#483018", outline="")
        elif codigo == 5:  # Moeda flutuante
            largura_moeda = 14 if (self.fotograma // 4) % 2 == 0 else 8
            cx = sx + BLOCO_PX // 2
            cy = sy + BLOCO_PX // 2
            self.tela.create_oval(cx - largura_moeda, cy - 16, cx + largura_moeda, cy + 16, fill="#FFD700", outline="#B8860B", width=2)
            self.tela.create_line(cx, cy - 9, cx, cy + 9, fill="#FFF8DC", width=2)
        elif codigo == 6:  # Cano verde
            self.tela.create_rectangle(sx + 3, sy, sx + BLOCO_PX - 3, sy + BLOCO_PX, fill="#00A800", outline="#004800", width=2)
            self.tela.create_rectangle(sx + 9, sy + 2, sx + 17, sy + BLOCO_PX - 2, fill="#58E858", outline="")
            topo_cano = (by > 0 and self.mapa[by - 1][bx] != 6)
            if topo_cano:
                self.tela.create_rectangle(sx, sy, sx + BLOCO_PX, sy + 16, fill="#00C800", outline="#004800", width=2)
                self.tela.create_rectangle(sx + 6, sy + 2, sx + 15, sy + 14, fill="#70F870", outline="")
        elif codigo == 7:  # Mastro / Bandeira
            cx = sx + BLOCO_PX // 2
            self.tela.create_rectangle(cx - 3, sy, cx + 3, sy + BLOCO_PX, fill="#E8E8E8", outline="#606060", width=1)
            if by == 4:
                self.tela.create_oval(cx - 7, sy - 6, cx + 7, sy + 8, fill="#FFD700", outline="#784000", width=2)
                self.tela.create_polygon(cx + 3, sy + 8, cx + 38, sy + 20, cx + 3, sy + 34, fill="#00B800", outline="#005000", width=2)
        elif codigo == 8:  # Pedra / Escada
            self.tela.create_rectangle(sx, sy, sx + BLOCO_PX, sy + BLOCO_PX, fill="#9A9A9A", outline="#404040", width=2)
            self.tela.create_rectangle(sx + 6, sy + 6, sx + BLOCO_PX - 6, sy + BLOCO_PX - 6, fill="#B8B8B8", outline="#585858", width=1)

    def _desenhar_castelo(self) -> None:
        sx = 56 * BLOCO_PX - self.camara_x
        sy = ALTURA_HUD + 7 * BLOCO_PX
        if sx + 160 < 0 or sx > LARGURA_JANELA:
            return
        self.tela.create_rectangle(sx + 10, sy + 36, sx + 130, sy + 3 * BLOCO_PX, fill="#B85020", outline="#582008", width=2)
        self.tela.create_rectangle(sx + 34, sy, sx + 106, sy + 36, fill="#B85020", outline="#582008", width=2)
        for i in range(4):
            ax = sx + 12 + i * 30
            self.tela.create_rectangle(ax, sy + 24, ax + 18, sy + 36, fill="#B85020", outline="#582008", width=2)
        self.tela.create_arc(sx + 52, sy + 86, sx + 88, sy + 144, start=0, extent=180, fill="#201818", outline="")
        self.tela.create_rectangle(sx + 52, sy + 115, sx + 88, sy + 3 * BLOCO_PX, fill="#201818", outline="")

    def _desenhar_cogumelo(self) -> None:
        if not self.estado["cog_ativo"]:
            return
        sx = int(self.estado["cog_x"]) * ESCALA - self.camara_x
        sy = ALTURA_HUD + int(self.estado["cog_y"]) * ESCALA
        self.tela.create_oval(sx, sy, sx + 36, sy + 26, fill="#E02020", outline="#600000", width=2)
        self.tela.create_oval(sx + 6, sy + 5, sx + 14, sy + 13, fill="#FFFFFF", outline="")
        self.tela.create_oval(sx + 22, sy + 5, sx + 30, sy + 13, fill="#FFFFFF", outline="")
        self.tela.create_rectangle(sx + 9, sy + 22, sx + 27, sy + 42, fill="#FCE0B0", outline="#604020", width=2)

    def _desenhar_inimigos(self) -> None:
        passo = (self.fotograma // 5) % 2
        for vivo, ix, iy, _vx in self.inimigos:
            if not vivo:
                continue
            sx = ix * ESCALA - self.camara_x
            sy = ALTURA_HUD + iy * ESCALA
            if sx + 40 < 0 or sx > LARGURA_JANELA:
                continue
            # Corpo tipo cogumelo castanho
            self.tela.create_oval(sx, sy + 2, sx + 36, sy + 28, fill="#984818", outline="#481800", width=2)
            self.tela.create_rectangle(sx + 8, sy + 22, sx + 28, sy + 36, fill="#F0C898", outline="#583010", width=2)
            # Olhos
            self.tela.create_rectangle(sx + 8, sy + 10, sx + 14, sy + 18, fill="#FFFFFF", outline="")
            self.tela.create_rectangle(sx + 22, sy + 10, sx + 28, sy + 18, fill="#FFFFFF", outline="")
            self.tela.create_rectangle(sx + 10, sy + 12, sx + 13, sy + 17, fill="#000000", outline="")
            self.tela.create_rectangle(sx + 23, sy + 12, sx + 26, sy + 17, fill="#000000", outline="")
            # Patas animadas
            desloc = 3 if passo == 0 else -3
            self.tela.create_oval(sx + 2 + desloc, sy + 33, sx + 16 + desloc, sy + 42, fill="#281408", outline="")
            self.tela.create_oval(sx + 20 - desloc, sy + 33, sx + 34 - desloc, sy + 42, fill="#281408", outline="")

    def _desenhar_jogador(self) -> None:
        inv = int(self.estado["invencivel"])
        if inv > 0 and (inv // 3) % 2 == 1:
            return
        grande = bool(self.estado["grande"])
        sx = int(self.estado["x"]) * ESCALA - self.camara_x
        sy = ALTURA_HUD + int(self.estado["y"]) * ESCALA
        w = 12 * ESCALA
        h = (22 if grande else 14) * ESCALA
        dir_ = int(self.estado["dir"])

        # Boné vermelho
        self.tela.create_rectangle(sx + 2, sy, sx + w - 2, sy + 10, fill="#E02020", outline="#600000", width=1)
        if dir_ >= 0:
            self.tela.create_rectangle(sx + 12, sy + 6, sx + w + 4, sy + 11, fill="#E02020", outline="#600000", width=1)
        else:
            self.tela.create_rectangle(sx - 4, sy + 6, sx + w - 12, sy + 11, fill="#E02020", outline="#600000", width=1)

        # Rosto e bigode
        self.tela.create_rectangle(sx + 4, sy + 10, sx + w - 4, sy + 22, fill="#F8C898", outline="#784820", width=1)
        olho_x = sx + 22 if dir_ >= 0 else sx + 10
        self.tela.create_rectangle(olho_x, sy + 13, olho_x + 4, sy + 18, fill="#000000", outline="")
        big_x = sx + 16 if dir_ >= 0 else sx + 6
        self.tela.create_rectangle(big_x, sy + 19, big_x + 14, sy + 22, fill="#482008", outline="")

        # Camisola vermelha e jardineiras azuis
        tronco_y = sy + 22
        tronco_fim = sy + h - 8
        self.tela.create_rectangle(sx + 3, tronco_y, sx + w - 3, tronco_fim, fill="#E02020", outline="#600000", width=1)
        self.tela.create_rectangle(sx + 5, tronco_y + 6, sx + w - 5, tronco_fim, fill="#1858D8", outline="#082868", width=1)
        self.tela.create_oval(sx + 8, tronco_y + 8, sx + 13, tronco_y + 13, fill="#FFD700", outline="")
        self.tela.create_oval(sx + w - 13, tronco_y + 8, sx + w - 8, tronco_y + 13, fill="#FFD700", outline="")

        # Botas
        passo = 3 if int(self.estado["vx"]) != 0 and (self.fotograma // 3) % 2 == 0 else 0
        self.tela.create_rectangle(sx + 2 - passo, sy + h - 8, sx + 16 - passo, sy + h, fill="#582808", outline="")
        self.tela.create_rectangle(sx + w - 16 + passo, sy + h - 8, sx + w - 2 + passo, sy + h, fill="#582808", outline="")

    def _desenhar_hud_e_rodape(self) -> None:
        self.tela.create_rectangle(0, 0, LARGURA_JANELA, ALTURA_HUD, fill="#181828", outline="")
        estado_txt = "SUPER MÁRIO" if self.estado["grande"] else "NORMAL"
        hud = (
            f"PONTOS: {int(self.estado['pontos']):05d}     "
            f"MOEDAS: {self.estado['moedas']}     "
            f"VIDAS: {self.estado['vidas']}     "
            f"ESTADO: {estado_txt}     "
            f"MUNDO 1-1"
        )
        self.tela.create_text(
            LARGURA_JANELA // 2, ALTURA_HUD // 2,
            text=hud, fill="#FFFFFF", font=("Consolas", 13, "bold")
        )

        y_rodape = ALTURA_HUD + ALTURA_MUNDO
        self.tela.create_rectangle(0, y_rodape, LARGURA_JANELA, ALTURA_TOTAL, fill="#101018", outline="")
        self.tela.create_text(
            14, y_rodape + ALTURA_RODAPE // 2,
            anchor="w", text=f"Evento: {self.estado['mensagem']}",
            fill="#F8E060", font=("Consolas", 10, "bold")
        )
        self.tela.create_text(
            LARGURA_JANELA - 14, y_rodape + ALTURA_RODAPE // 2,
            anchor="e", text="[←/→ ou A/D] Mover   [Espaço/W] Saltar   [R] Reiniciar   [Esc] Sair",
            fill="#C8D0E0", font=("Consolas", 9)
        )

        if self.estado["vitoria"] or self.estado["fim_jogo"]:
            titulo = "VITÓRIA! CHEGASTE À BANDEIRA!" if self.estado["vitoria"] else "FIM DE JOGO!"
            cor_borda = "#00D840" if self.estado["vitoria"] else "#E02020"
            self.tela.create_rectangle(220, 210, 740, 350, fill="#141420", outline=cor_borda, width=4)
            self.tela.create_text(480, 255, text=titulo, fill="#FFFFFF", font=("Arial", 20, "bold"))
            self.tela.create_text(
                480, 295,
                text=f"Pontuação Final: {self.estado['pontos']}",
                fill="#FFD700", font=("Consolas", 14, "bold")
            )
            self.tela.create_text(
                480, 325,
                text="Prime [R] para jogar novamente ou [Esc] para sair.",
                fill="#D0D8E8", font=("Consolas", 11)
            )

    def desenhar(self) -> None:
        alvo_camara = int(self.estado["x"]) * ESCALA - LARGURA_JANELA // 3
        max_camara = 60 * BLOCO_PX - LARGURA_JANELA
        self.camara_x = max(0, min(max_camara, alvo_camara))

        self.tela.delete("all")
        self._desenhar_fundo()
        self._desenhar_castelo()
        for by in range(12):
            for bx in range(60):
                cod = self.mapa[by][bx]
                if cod != 0:
                    self._desenhar_bloco(bx, by, cod)
        self._desenhar_cogumelo()
        self._desenhar_inimigos()
        self._desenhar_jogador()
        self._desenhar_hud_e_rodape()

    def ciclo(self) -> None:
        self._enviar_comandos()
        if not self._ler_fotograma_motor():
            self.encerrar()
            return
        self.fotograma += 1
        self.desenhar()
        if self.teste_auto and self.fotograma >= 15:
            self.encerrar()
            return
        self.raiz.after(33, self.ciclo)

    def encerrar(self) -> None:
        if self.processo.poll() is None and self.processo.stdin is not None:
            try:
                self.processo.stdin.write("9000\n")
                self.processo.stdin.flush()
                self.processo.wait(timeout=2)
            except Exception:
                self.processo.kill()
        self.raiz.destroy()

    def executar(self) -> int:
        self.desenhar()
        self.raiz.after(33, self.ciclo)
        self.raiz.mainloop()
        return 0


def principal() -> int:
    teste_auto = "--teste-auto" in sys.argv
    janela = JanelaSuperMario2D(teste_auto=teste_auto)
    return janela.executar()


if __name__ == "__main__":
    raise SystemExit(principal())
