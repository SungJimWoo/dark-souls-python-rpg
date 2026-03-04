
# 🛡️ Dark Souls — RPG em Terminal (Python)

Um RPG em modo texto inspirado no universo de Dark Souls, desenvolvido em Python utilizando Programação Orientada a Objetos.

O projeto foi criado como prática de organização modular de código, implementação de mecânicas de combate e desenvolvimento de sistemas de RPG em ambiente de terminal.

---

## 👨‍💻 Autores

- **André Henrique Fiatkoski Lustosa**
- **Matias Julian Bulacio**

GitHub: https://github.com/SungJimWoo

---

## 🎮 Funcionalidades

- Sistema de batalhas com inimigos aleatórios e chefes
- Inventário dinâmico (poções, armas, armaduras)
- NPCs interativos:
  - **Loja de Poções**
  - **Ferreiro** (compra de equipamentos)
  - **Estalagem** (cura)
- Equipamento e uso de itens durante e fora da batalha
- Gold e recompensas por vitórias

---

## 🗂️ Estrutura do Projeto

```
dark_souls/
│
├── game.py                   # Código principal do jogo
├── utils.py                  # Função Clear
│
├── inimigos/                 # Chefes e inimigos normais
│   ├── __init__.py
│   ├── chefe.py
│   ├── minion.py
│   ├── minion1.py
│   ├── minion2.py
│   ├── minion3.py
│   ├── minion4.py
│   └── minion5.py
│
├── itens/                    # Todos os itens utilizáveis
│   ├── __init__.py
│   ├── arma.py
│   ├── armadura.py
│   ├── item.py
│   └── pocao.py
│
├── jogadores/                # Classes jogáveis
│   ├── __init__.py
│   ├── jogador.py
│   └── cavaleiro.py
│
├── npcs/                     # Personagens não jogáveis
│   ├── __init__.py
│   ├── estalagem.py
│   ├── ferreiro.py
│   └── loja_pocoes.py
│  
└── README.md
```
---

## ▶️ Como Rodar

1. Acesse o diretório do projeto:

```bash
cd dark_souls
```

2. Execute o jogo:

```bash
python game.py
```

---

## 💡 Requisitos

- Python 3.10+
- Terminal que aceite `input()` para interação

---

## 🎯 Objetivo Educacional

Este projeto foi construído para desenvolver habilidades em:

- Programação Orientada a Objetos (POO)
- Estruturação modular com pacotes Python
- Lógica de RPG (turnos, buffs, inventário)
- Leitura e manipulação de atributos via terminal

---

## 📄 Licença

Projeto acadêmico livre para fins educacionais e aperfeiçoamento pessoal.

Uniandrade — 5º Período de Ciência da Computação — 2025
