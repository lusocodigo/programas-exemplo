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

### Navegador Web (`WebAssembly` — `.html` autónomo, qualquer sistema operativo)

```bash
lusocodigo compilar jogos/super_mario_luso/super_mario_luso_2d.luso formato executavel_web saida super_mario_luso_2d.html
```

Abre `super_mario_luso_2d.html` diretamente em qualquer navegador moderno (Chrome, Firefox, Edge, Safari) sem servidor nem dependências.

### Android (pacote `.apk` nativo — assinado v1/v2 sem ferramentas externas nem Java)

```bash
lusocodigo compilar jogos/super_mario_luso/super_mario_luso_2d.luso formato executavel_android saida super_mario_luso_2d.apk
```

> **Nota de compatibilidade:** As versões Windows (`PE32+`), Android (`.apk` e aplicação Web instalável sem ligação à rede) e Navegador (`WebAssembly`) foram validadas em execução; os empacotadores Linux (`ELF64` X11) e macOS (`Mach-O` AppKit/CoreGraphics) são gerados diretamente a partir do mesmo código `.luso`.

### Controlos na Janela 2D

- **Andar para a esquerda / direita:** `←` / `→` ou `A` / `D`
- **Olhar para cima:** `↑` ou `W`
- **Agachar / Olhar para baixo / Entrar em túnel:** `↓` ou `S`
- **Saltar:** `Espaço`
- **Correr / Segurar e atirar casco:** `1` ou `,` (no telemóvel, toque em **CORRER**)
- **Disparar Bola de Fogo (em modo Flor de Fogo):** `2` ou `.` (no telemóvel, botão **FOGO**)
- **Ligar/Desligar música:** `M`
- **Reiniciar nível:** `R`
- **Voltar ao Mapa / Sair:** `Esc`

---

## Arquitetura Modular do Projeto

O código-fonte está organizado em módulos pequenos e independentes para facilitar o ensino, a manutenção e novas contribuições:

```text
jogos/super_mario_luso/
├── super_mario_luso_2d.luso   # Ponto de entrada e ciclo principal (~115 linhas)
├── audio/
│   └── partituras.luso        # Partituras completas dos 11 níveis, Estrela, fanfarra e derrota
├── nucleo/
│   ├── estado.luso            # Estruturas (Jogador, Jogo, Cogumelo, BolaFogo) e persistência local
│   ├── fisica.luso            # Colisões, poderes, inimigos, blocos secretos e salas bónus
│   └── audio.luso             # Sequenciador multi-timbre e efeitos em 2 canais
├── graficos/
│   ├── formas.luso            # Primitivas suaves e degradês 2D
│   ├── brasao.luso            # Brasão oficial LusoCódigo (5 quinas) e moedas
│   ├── personagens.luso       # Figuras de alta definição (Mário, Patrulheiro, Tartaruga, Planta, Flor, Estrela)
│   ├── cenario.luso           # 11 paletas temáticas, blocos 48×48 e castelo
│   └── interface.luso         # Dígitos, painel de estado superior e Mapa do Mundo (11 ilhas)
└── niveis/
    ├── comum_niveis.luso      # Auxiliares de mapas, inimigos e 11 variantes de salas bónus
    ├── registo_niveis.luso    # Registo central (onde ligar novos níveis)
    └── nivel_01..11.luso      # 11 níveis oficiais desbloqueáveis
```

---

## Funcionalidades

- **Mapa do Mundo e 11 Níveis Desbloqueáveis:** Planície Lusitana (1), Colinas do Sol (2), Gruta Subterrânea (3), Ponte das Nuvens (4), Fortaleza Final (5), Terras de Gelo (6), Cidadela do Dragão (7), Deserto das Pirâmides (8), Armada Aérea Final (9), Estrada Estelar (10) e Selva Tropical (11), com progresso guardado localmente (`sistema_guardar_valor` / `sistema_ler_valor`)
- **11 Salas Bónus Distintas e Entradas Secretas:** cada nível tem uma câmara bónus própria (vida extra, estrela, multi-moedas e desafios) com entradas escondidas em canos guardados ou plataformas elevadas
- **Arquitetura Modular para Contribuições (`niveis/`):** qualquer pessoa pode criar um novo nível (ex.: `niveis/nivel_12.luso`), registá-lo em [`niveis/registo_niveis.luso`](niveis/registo_niveis.luso) e abrir um Pedido de Integração (*Pull Request*) — vê o guia em [`niveis/README.md`](niveis/README.md)
- **Motor 100% autónomo:** usa as chamadas ao sistema operativo do LusoCódigo (`sistema_criar_janela`, `sistema_janela_ativa`, `sistema_limpar_janela`, `sistema_desenhar_retângulo`, `sistema_mostrar_janela`, `sistema_tecla_premida`, `sistema_esperar_milissegundos`, `sistema_tocar_som`, `sistema_guardar_valor`, `sistema_ler_valor`)
- **Gráficos de alta definição (`960 × 576`) e Áudio Multi-Timbre:** figuras detalhadas do Mário, Patrulheiros, Tartarugas, Besouros Blindados e Plantas Carnívoras, 11 músicas completas em 2 canais (melodia e baixo sincronizados), fanfarras de bandeira e castelo, tema final e efeitos sonoros clássicos
- **Física sub-píxel em tempo real:** aceleração horizontal, atrito, salto único por clique com altura variável, margem de salto ao sair da borda (*coyote time*) e reserva antecipada de salto (*jump buffer*)
