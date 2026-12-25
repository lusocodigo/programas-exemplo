# Módulo de Níveis — Super Mário Luso 2D (`.luso`)

Esta pasta contém o sistema modular de níveis do **Super Mário Luso 2D**, escrito **100% em LusoCódigo (Nível 3)**.

Qualquer pessoa pode criar um novo nível (ex.: Nível 6, Nível 7, ...) e abrir um **Pedido de Integração (*Pull Request*)** para expandir o Mapa do Mundo do jogo!

---

## Estrutura da Pasta

- [`comum_niveis.luso`](comum_niveis.luso) — Estruturas (`Inimigo`, `DefinicaoNivel`) e funções auxiliares (`colocar_chao`, `colocar_cano`, `colocar_escada`, `colocar_bandeira`, `adicionar_inimigo`).
- [`nivel_01.luso`](nivel_01.luso) a [`nivel_05.luso`](nivel_05.luso) — Os 5 níveis oficiais desbloqueáveis no Mapa do Mundo.
- [`registo_niveis.luso`](registo_niveis.luso) — Registo central onde cada nível é importado e ligado ao Mapa do Mundo.

---

## Como Criar o Teu Próprio Nível (Passo a Passo)

1. Copia `nivel_01.luso` para `nivel_06.luso` (ou o número seguinte disponível).
2. Renomeia a função para `construir_nivel_06` e devolve `DefinicaoNivel(6, tema, largura, 12, meta_x, tempo_limite, mapa, inimigos)`.
3. Regista o nível em [`registo_niveis.luso`](registo_niveis.luso):
   - Adiciona `importar "nivel_06.luso"`
   - Atualiza `total_niveis()` (ex.: `devolver 6`)
   - Adiciona `se_não_se num igual 6: devolver construir_nivel_06()` em `carregar_nivel`.
4. O **Mapa do Mundo** adapta-se automaticamente ao número de níveis em `total_niveis()`.

### Códigos de Blocos

| Código | Elemento |
|--------|----------|
| `0` | Ar (vazio) |
| `1` | Chão sólido (com relva na linha `10`) |
| `2` | Tijolo partível (em estado Super Mário) |
| `3` | Bloco surpresa `?` com moeda |
| `4` | Bloco usado |
| `5` | Moeda flutuante |
| `6` | Cano verde (usar `colocar_cano`) |
| `7` | Mastro e bandeira de meta (usar `colocar_bandeira`) |
| `8` | Pedra sólida (escadas e pontes) |
| `9` | Bloco surpresa `?` com cogumelo/flor/estrela |
| `10` | Cano com túnel secreto (usar `colocar_cano_tunel`) |

### Temas Visuais (`1` a `5`)

| Tema | Ambiente |
|------|----------|
| `1` | Planície Lusitana (dia azul clássico) |
| `2` | Colinas do Sol (pôr-do-sol dourado) |
| `3` | Gruta Subterrânea (caverna escura) |
| `4` | Ponte das Nuvens (céu alto) |
| `5` | Fortaleza Final (noite estrelada e lava) |

### Tipos de Inimigos

- `0` — Patrulheiro (Goomba)
- `1` — Tartaruga (Koopa)

---

## Como Testar Antes de Abrir *Pull Request*

Na raiz do repositório `programas-exemplo`:

```bash
# 1. Verificar sintaxe e tipos em LusoCódigo
lusocodigo verificar jogos/super_mario_luso/super_mario_luso_2d.luso

# 2. Compilar e jogar no navegador (WebAssembly)
lusocodigo compilar jogos/super_mario_luso/super_mario_luso_2d.luso formato executavel_web saida super_mario_luso_2d.html
```

Quando tudo estiver a funcionar sem abismos impossíveis, abre o teu *Pull Request* descrevendo o tema e a ideia do nível!
