# Super Mário Luso

Jogo de plataformas na consola inspirado no clássico *Mundo 1-1*, escrito integralmente em **LusoCódigo (Nível 3)** e compilado diretamente para executável nativo sem dependências externas.

---

## Funcionalidades Implementadas

- **Mapa 2D com câmara horizontal deslizante:** cenário de 48 colunas por 10 linhas com janela visível de 28 colunas centrada no jogador.
- **Blocos e interações:**
  - `=` — Chão sólido
  - `#` — Tijolo (o Super Mário pode parti-lo ao bater por baixo!)
  - `?` — Bloco surpresa com moeda (`+100` pontos) ou cogumelo mágico (`+500` pontos e transformação em **Super Mário**)
  - `.` — Bloco usado
  - `o` — Moeda flutuante (`+100` pontos)
  - `H` — Cano sólido
  - `P` — Mastro e bandeira de meta (vitória com bónus por vidas e moedas restantes)
- **Física e inimigos:**
  - Gravidade e salto vertical ou diagonal
  - Inimigos patrulheiros (`g`) que invertem direção em paredes e abismos; saltar por cima esmaga-os (`+200` pontos e ressalto)
  - Proteção de cogumelo: se o Super Mário for atingido de lado por um inimigo, encolhe em vez de perder uma vida
- **Controlo por turnos na consola:**
  - `a` — Mover para a esquerda
  - `d` — Mover para a direita
  - `w` — Saltar para cima
  - `e` — Saltar para a direita
  - `q` — Saltar para a esquerda
  - `s` — Esperar (aplicar gravidade)
  - `r` — Reiniciar o nível
  - `x` — Sair do jogo

---

## Como Compilar e Jogar

### Verificar

```bash
lusocodigo verificar super_mario_luso.luso
```

### Compilar no Windows (`x86_64`)

```powershell
lusocodigo compilar super_mario_luso.luso arquitetura x86_64 formato executavel_windows saida super_mario_luso.exe
.\super_mario_luso.exe
```

### Compilar no Linux (`x86_64`)

```bash
lusocodigo compilar super_mario_luso.luso arquitetura x86_64 formato executavel_linux saida super_mario_luso
chmod +x super_mario_luso
./super_mario_luso
```
