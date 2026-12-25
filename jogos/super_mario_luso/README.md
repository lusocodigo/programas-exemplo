# Super Mário Luso

Jogo de plataformas inspirado no clássico *Mundo 1-1*, escrito **100% em LusoCódigo (Nível 3)** — sem Python, sem compilador C e sem dependências externas.

---

## Como Compilar e Jogar em Ambiente 2D Real (`super_mario_luso_2d.luso`)

Um único ficheiro `.luso` compila diretamente para um executável nativo Windows (`.exe`) com janela gráfica 2D (`320 × 192` a escala `3×` = `960 × 576`), fundo com paralaxe, sprites coloridos e teclado em tempo real:

```powershell
lusocodigo compilar jogos/super_mario_luso/super_mario_luso_2d.luso arquitetura x86_64 formato executavel_windows saida super_mario_luso_2d.exe
.\super_mario_luso_2d.exe
```

### Controlos na Janela 2D

- **Mover:** `←` / `→` ou `A` / `D`
- **Correr:** `Shift`
- **Saltar:** `↑`, `W` ou `Espaço`
- **Reiniciar:** `R`
- **Sair:** `Esc`

---

## Funcionalidades

- **Motor 100% autónomo:** usa as primitivas gráficas nativas do LusoCódigo (`janela_criar`, `janela_ativa`, `janela_limpar`, `janela_retangulo`, `janela_apresentar`, `tecla_premida`, `esperar_ms`)
- **Física sub-píxel em tempo real:** aceleração horizontal, atrito, salto com altura variável e gravidade
- **Cenário `60 × 12` blocos:** chão texturado, tijolos partíveis em estado **Super Mário**, blocos `?` com moedas e cogumelo mágico, canos verdes, escadas de pedra, mastro com bandeira e castelo final
- **Inimigos patrulheiros:** invertem direção em obstáculos; saltar por cima esmaga-os

---

## Versão Alternativa em Consola Pura

Para sistemas sem janela gráfica nativa (ou Linux/macOS em consola), está também disponível [`super_mario_luso.luso`](super_mario_luso.luso):

```powershell
lusocodigo compilar jogos/super_mario_luso/super_mario_luso.luso arquitetura x86_64 formato executavel_windows saida super_mario_luso.exe
.\super_mario_luso.exe
```
