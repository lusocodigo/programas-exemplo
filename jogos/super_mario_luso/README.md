# Super Mário Luso

Jogo de plataformas inspirado no clássico *Mundo 1-1*, com **ambiente gráfico 2D em tempo real** e motor de física nativo escrito em **LusoCódigo (Nível 3)**.

---

## Como Jogar em Ambiente 2D Real (Recomendado)

Toda a física, colisões AABB, inimigos, blocos surpresa e regras do jogo correm em [`motor_2d.luso`](motor_2d.luso) (compilado nativamente para executável sem dependências externas), enquanto [`jogar_2d.py`](jogar_2d.py) abre a janela 2D em tempo real (30 FPS) usando `tkinter`.

```powershell
python jogos/super_mario_luso/jogar_2d.py
```

O script compila automaticamente `motor_2d.luso` na primeira execução.

### Controlos na Janela 2D

- **Mover:** `←` / `→` ou `A` / `D`
- **Saltar:** `↑`, `W` ou `Espaço`
- **Reiniciar:** `R`
- **Sair:** `Esc`

---

## Funcionalidades do Motor 2D (`motor_2d.luso`)

- **Mapa 2D (`60 × 12` blocos, `16` unidades/bloco)** com câmara horizontal deslizante e paralaxe de nuvens e colinas
- **Física sub-píxel em tempo real:** aceleração horizontal, atrito, salto com altura variável e gravidade
- **Blocos e interações:**
  - Chão sólido, escadas de pedra e canos verdes clássicos
  - Tijolos (partíveis por baixo quando estás em **Super Mário**)
  - Blocos `?` com moedas (`+100` pontos) e cogumelo mágico (`+500` pontos e transformação em **Super Mário**)
  - Moedas flutuantes animadas (`+100` pontos)
  - Mastro, bandeira de meta e castelo final
- **Inimigos patrulheiros:** invertem direção em obstáculos; saltar por cima esmaga-os (`+200` pontos e ressalto)

---

## Versão Alternativa em Consola Pura

Também está incluída a versão 100% consola [`super_mario_luso.luso`](super_mario_luso.luso), compilável diretamente para um único executável autónomo:

```powershell
lusocodigo compilar jogos/super_mario_luso/super_mario_luso.luso arquitetura x86_64 formato executavel_windows saida super_mario_luso.exe
.\super_mario_luso.exe
```
