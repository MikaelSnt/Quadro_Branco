# Quadro Branco

![Banner do Quadro Branco](banner_quadrobranco.jpeg)

Aplicativo desktop de desenho vetorial feito em Python + Tkinter, seguindo a arquitetura MVC (Model–View–Controller) e com interface personalizada em estilo pixel art.

## Autores

- Dayvid Antonio Soares Caldeira
- Mikael Santos Pinheiro
- Maria Eduarda dos Santos Souza

## Executável pronto (Windows)

O executável já está gerado em `State/QuadroBranco.exe`. Se você enviar o projeto ou o arquivo para alguém no Windows, basta baixar o `State/QuadroBranco.exe` e dar duplo clique para abrir — não precisa instalar Python nem rodar PyInstaller. Funciona apenas em Windows (no Linux não é executável nativamente; lá seria necessário rodar o código-fonte em Python ou gerar um binário próprio no Linux).

> Observação: por ser um `.exe` sem assinatura digital, o Windows Defender ou o SmartScreen podem exibir aviso na primeira abertura (basta clicar em **Mais informações** e **Executar mesmo assim**).

## ✨ Funcionalidades
- Ferramentas de desenho:
  - Rabisco livre (lápis)
  - Linha reta
  - Retângulo
  - Oval e Círculo
  - Polígono livre (duplo clique para finalizar)
  - Polígono regular (botão direito aumenta lados, clique esquerdo diminui, duplo clique finaliza)
  - Borracha
- Seleção e edição:
  - Clique para selecionar uma figura ou Ctrl + Clique para selecionar várias
  - Arrastar para selecionar por área (retângulo tracejado)
  - Mover figuras selecionadas
  - Alterar cor de borda e preenchimento em tempo real
  - Agrupar múltiplas figuras em uma FiguraComposta
- Organização e histórico:
  - Grade auxiliar opcional (Com grade / Sem grade)
  - Redimensionamento da área de desenho (800 x 600 e 1920 x 1300)
  - Desfazer (Ctrl+Z) e Refazer (Ctrl+Y)
  - Copiar (Ctrl+C) e Colar (Ctrl+V)
  - Controle de camadas (avançar/recuar e enviar para frente/trás)
- Persistência:
  - Salvar e abrir projetos em formato .json

## ⌨️ Atalhos de Teclado e Mouse

| Atalho | Ação |
|---|---|
| Ctrl + Z | Desfazer última ação |
| Ctrl + Y | Refazer ação |
| Ctrl + C | Copiar figuras selecionadas |
| Ctrl + V | Colar figuras copiadas |
| Delete | Apagar figuras selecionadas |
| ↑ / ↓ | Trazer para o topo / Enviar para o fundo |
| → / ← | Avançar uma camada / Recuar uma camada |
| Ctrl + Clique | Selecionar/desselecionar múltiplas figuras |
| Duplo Clique | Finalizar Polígono ou Polígono Regular |
| Botão Direito | Aumentar lados do Polígono Regular |

## 📁 Estrutura do Projeto
```text
├── main.py                         # Ponto de entrada da aplicação
├── banner.png                      # Banner pixel art do repositório
├── icon.png                        # Ícone pixel art do aplicativo
├── State/
│   ├── QuadroBranco.exe            # Executável Windows pronto para abrir
│   └── icone.ico                   # Ícone multi-resolução usado no build
├── model/
│   └── modelo.py                   # Classes de figuras, grade e salvar/abrir JSON
├── view/
│   ├── visao.py                    # Interface base (menus, botões e canvas)
│   ├── estilo.py                   # Tema pixel art, capa e cursor personalizado
│   └── imagens/                    # Assets PNG (capa, fundo, botões, ícones)
└── controller/
    ├── controlador.py              # Eventos, histórico, camadas e redesenho
    └── FerramentasFiguras.py       # Lógica de interação de cada ferramenta
```

## 🚀 Como Executar
1. Certifique-se de ter o Python 3.10+ instalado (o tkinter já vem incluído na maioria das instalações).
2. Clone o repositório e entre na pasta:
   ```bash
   git clone <url-do-seu-repositorio>
   cd <pasta-do-projeto>
   ```
3. Execute o programa:
   ```bash
   python main.py
   ```

## 🛠️ Tecnologias Utilizadas
- Python (dataclasses, abc, json, math, copy)
- Tkinter (GUI e Canvas)