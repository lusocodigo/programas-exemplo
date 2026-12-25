# Super Mário Luso 2D

[![▶ Jogar no Navegador (WebAssembly)](https://img.shields.io/badge/%E2%96%B6%20Jogar%20Agora%20no%20Navegador-WebAssembly-22c55e?style=for-the-badge)](https://lusocodigo.org/jogos/super-mario-luso/)

Jogo de plataformas 2D inspirado no clássico *Mundo 1-1*, escrito **100% em LusoCódigo (Nível 3)** — sem Python, sem compilador C e sem dependências externas.

<a href="https://lusocodigo.org/jogos/super-mario-luso/">
  <img src="preview.png" alt="Super Mário Luso 2D em LusoCódigo" width="760" />
</a>

---

## Como Compilar e Jogar em Ambiente 2D Real (`super_mario_luso_2d.luso`)

Um único ficheiro `.luso` compila diretamente para executável nativo sem Python e sem bibliotecas externas:

### Windows (`x86_64` — GDI32 / User32)

```powershell
lusocodigo compilar jogos/super_mario_luso/super_mario_luso_2d.luso arquitetura x86_64 formato executavel_windows saida super_mario_luso_2d.exe
.\super_mario_luso_2d.exe
```

### Linux (`x86_64` — X11 direto via chamadas ao sistema)

```bash
lusocodigo compilar jogos/super_mario_luso/super_mario_luso_2d.luso arquitetura x86_64 formato executavel_linux saida super_mario_luso_2d
chmod +x super_mario_luso_2d
./super_mario_luso_2d
```

### macOS (`x86_64` — Mach-O com AppKit / CoreGraphics)

```bash
lusocodigo compilar jogos/super_mario_luso/super_mario_luso_2d.luso arquitetura x86_64 formato executavel_macos saida super_mario_luso_2d
chmod +x super_mario_luso_2d
./super_mario_luso_2d
```

### Navegador Web (`WebAssembly` — `.html` autónomo, qualquer SO)

```bash
lusocodigo compilar jogos/super_mario_luso/super_mario_luso_2d.luso formato executavel_web saida super_mario_luso_2d.html
```

Abre `super_mario_luso_2d.html` diretamente em qualquer navegador moderno (Chrome, Firefox, Edge, Safari) sem servidor nem dependências.

> **Nota de compatibilidade:** As versões Windows (`PE32+`) e Navegador (`WebAssembly` no motor V8) foram validadas em execução; os empacotadores Linux (`ELF64` X11) e macOS (`Mach-O` AppKit/CoreGraphics) foram validados estruturalmente e beneficiam de teste em máquina Linux/macOS real.

### Controlos na Janela 2D

- **Andar para a esquerda / direita:** `←` / `→` ou `A` / `D`
- **Olhar para cima:** `↑` ou `W`
- **Agachar / Olhar para baixo / Entrar em túnel (apenas em canos secretos):** `↓` ou `S`
- **Saltar (1 clique por salto):** `Espaço`
- **Correr / Segurar e atirar casco de tartaruga:** `1` ou `,` (tecla à escolha para troca de mãos; no telemóvel, toque em **CORRER**)
- **Disparar Bola de Fogo (em modo Flor de Fogo):** `2` ou `.` (tecla à escolha para troca de mãos; no telemóvel, botão **FOGO**)
- **Ligar/Desligar música:** `M`
- **Reiniciar nível:** `R`
- **Voltar ao Mapa / Sair:** `Esc`

---

## Arquitetura Modular do Projeto

O código-fonte está organizado em módulos pequenos e independentes para facilitar o ensino, a manutenção e novas contribuições:

```text
jogos/super_mario_luso/
├── super_mario_luso_2d.luso   # Ponto de entrada e ciclo principal (~95 linhas)
├── audio/
│   └── partituras.luso        # Melodia completa, baixo, fanfarra e derrota
├── nucleo/
│   ├── estado.luso            # Estruturas (Jogador, Jogo, Cogumelo, BolaFogo)
│   ├── fisica.luso            # Colisões, poderes, inimigos e partículas
│   └── audio.luso             # Sequenciador de música e efeitos em 2 canais
├── graficos/
│   ├── brasao.luso            # Brasão oficial LusoCódigo (5 quinas) e moedas
│   ├── personagens.luso       # Sprites HD (Mário, Goomba, Koopa, Flor, Estrela)
│   ├── cenario.luso           # 5 paletas temáticas, blocos 48×48 e castelo
│   └── interface.luso         # Dígitos, HUD superior e Mapa do Mundo
└── niveis/
    ├── comum_niveis.luso      # Auxiliares para desenhar mapas e inimigos
    ├── registo_niveis.luso    # Registo central (onde ligar novos níveis)
    └── nivel_01..05.luso      # 5 níveis oficiais desbloqueáveis
```

---

## Funcionalidades

- **Mapa do Mundo e 5 Níveis Desbloqueáveis:** Planície Lusitana (Nível 1), Colinas do Sol (Nível 2), Gruta Subterrânea (Nível 3), Ponte das Nuvens (Nível 4) e Fortaleza Final (Nível 5)
- **Arquitetura Modular para Contribuições (`niveis/`):** qualquer pessoa pode criar um novo nível (ex.: `niveis/nivel_06.luso`), registá-lo em [`niveis/registo_niveis.luso`](niveis/registo_niveis.luso) e abrir um *Pull Request* — vê o guia em [`niveis/README.md`](niveis/README.md)
- **Motor 100% autónomo:** usa as primitivas gráficas nativas do LusoCódigo (`janela_criar`, `janela_ativa`, `janela_limpar`, `janela_retângulo`, `janela_apresentar`, `tecla_premida`, `esperar_milissegundos`, `som_tocar`)
- **Gráficos HD (`640 × 384`) e Áudio 8-bit em 2 Canais:** sprites detalhados do Mário, Patrulheiros (Goombas) e Tartarugas (Koopas), cenários com 5 paletas temáticas, música contínua e efeitos sonoros em paralelo
- **Física sub-píxel em tempo real:** aceleração horizontal, atrito, salto único por clique com altura variável, *coyote time* e *jump buffer*

---

## Versão Alternativa em Consola Pura

Para sistemas sem janela gráfica nativa (ou Linux/macOS em consola), está também disponível [`super_mario_luso.luso`](super_mario_luso.luso):

```powershell
lusocodigo compilar jogos/super_mario_luso/super_mario_luso.luso arquitetura x86_64 formato executavel_windows saida super_mario_luso.exe
.\super_mario_luso.exe
```
