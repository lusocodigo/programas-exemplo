<div align="center">

# Programas de Exemplo em LusoCódigo (`.luso`)

[![Linguagem LusoCódigo](https://img.shields.io/badge/LusoC%C3%B3digo-%3E%3D0.3.0-0d9488?style=for-the-badge)](https://github.com/lusocodigo/lusocodigo)
[![Jogar Demo WebAssembly](https://img.shields.io/badge/%E2%96%B6%20Jogar%20no%20Navegador-Super%20M%C3%A1rio%20Luso%202D-22c55e?style=for-the-badge)](https://lusocodigo.org/jogos/super-mario-luso/)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-e5b94e?style=for-the-badge)](LICENSE)

Repositório oficial de programas de exemplo, jogos e demonstrações escritos em **LusoCódigo** (linguagem 100% Português), com compilação direta para executáveis nativos e WebAssembly sem dependências externas.

<a href="https://lusocodigo.org/jogos/super-mario-luso/">
  <img src="jogos/super_mario_luso/preview.png" alt="Super Mário Luso 2D escrito em LusoCódigo a correr em WebAssembly" width="760" />
</a>

</div>

---

## Requisitos

- **Compilador LusoCódigo** (`>= 0.3.0`):

```bash
python -m pip install lusocodigo
```

---

## Catálogo de Programas

| Programa | Nível | Pasta | Descrição |
|----------|-------|-------|-----------|
| **Super Mário Luso 2D** | Nível 3 | [jogos/super_mario_luso/](jogos/super_mario_luso/README.md) | Jogo de plataformas 2D nativo e autónomo (`.luso` → `.exe` sem Python nem dependências) + versão alternativa em consola |

---

## Como Verificar, Compilar e Executar

### Compilar e Jogar em Ambiente 2D Real (`Super Mário Luso 2D`)

```powershell
# Windows
lusocodigo compilar jogos/super_mario_luso/super_mario_luso_2d.luso arquitetura x86_64 formato executavel_windows saida super_mario_luso_2d.exe
.\super_mario_luso_2d.exe
```

```bash
# Linux (X11)
lusocodigo compilar jogos/super_mario_luso/super_mario_luso_2d.luso arquitetura x86_64 formato executavel_linux saida super_mario_luso_2d
chmod +x super_mario_luso_2d && ./super_mario_luso_2d

# macOS (AppKit / CoreGraphics)
lusocodigo compilar jogos/super_mario_luso/super_mario_luso_2d.luso arquitetura x86_64 formato executavel_macos saida super_mario_luso_2d
chmod +x super_mario_luso_2d && ./super_mario_luso_2d

# Navegador Web (WebAssembly + HTML autónomo, sem dependências)
lusocodigo compilar jogos/super_mario_luso/super_mario_luso_2d.luso formato executavel_web saida super_mario_luso_2d.html
```

### Verificar sintaxe e tipos de um ficheiro `.luso`

```bash
lusocodigo verificar jogos/super_mario_luso/super_mario_luso.luso
```

### Compilar no Windows (`x86_64`)

```powershell
lusocodigo compilar jogos/super_mario_luso/super_mario_luso.luso arquitetura x86_64 formato executavel_windows saida super_mario_luso.exe
.\super_mario_luso.exe
```

### Compilar no Linux (`x86_64`)

```bash
lusocodigo compilar jogos/super_mario_luso/super_mario_luso.luso arquitetura x86_64 formato executavel_linux saida super_mario_luso
chmod +x super_mario_luso
./super_mario_luso
```

---

## Contribuir

Contribuições com novos jogos, utilitários e desafios pedagógicos em LusoCódigo são muito bem-vindas:

1. Escreve todo o código, comentários e documentação em **LusoCódigo (linguagem 100% Português)** e em **minúsculas** para diretivas, palavras-chave e identificadores.
2. Verifica o programa com `lusocodigo verificar <ficheiro.luso>` e testa a compilação nativa antes de abrir um Pedido de Integração (*Pull Request*).
3. Inclui um `README.md` na pasta do programa a explicar o objetivo e como jogar ou utilizar.
