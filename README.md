# 💰 FinanControl

Sistema de controle financeiro pessoal em Python. Permite cadastrar receitas, despesas e metas financeiras, acompanhar o saldo e ver gráficos.

O projeto tem **três interfaces que usam o mesmo banco de dados SQLite** (`src/database/financontrol.db`): o que é cadastrado em uma aparece nas outras.

| Interface | Arquivo | Para que serve |
|---|---|---|
| **Tkinter** (desktop) | `src/interface.py` | Interface principal: cadastro, edição, exclusão, filtros e gráficos |
| **Pygame** | `src/metas_pygame.py` | Tela de metas com barras de progresso animadas |
| **Django** (web) | `src/web/` | Página de resumo e painel para cadastrar, editar e excluir |

![Tela principal (Tkinter)](./docs/financontrol.png)

![Tela de metas em Pygame (dados de exemplo)](./docs/metas_pygame.png)

*Tela de metas em Pygame (dados de exemplo)*

---

## ✨ Funcionalidades

- Cadastro, edição e exclusão de receitas, despesas e metas financeiras
- Organização por categorias e filtro de despesas por categoria
- Cálculo do saldo e do progresso de cada meta
- Gráficos com Matplotlib
- Tela de metas animada em Pygame
- Versão web em Django: página de resumo e painel de administração
- Persistência dos dados em SQLite, compartilhada pelas três interfaces

---

## 🛠️ Tecnologias

- Python 3.10 ou mais novo
- SQLite
- Tkinter
- Matplotlib
- tkcalendar
- Pygame
- Django 5.2

---

## 📁 Estrutura do projeto

```
src/
├── interface.py      # interface principal (Tkinter)
├── metas_pygame.py   # tela de metas animada (Pygame)
├── manage.py         # comando que roda a versão web (Django)
├── main.py           # versão de terminal
├── database/         # banco SQLite e funções com SQL (database.py)
├── models/           # classes Movimentacao, Receita, Despesa e MetaFinanceira
├── relatorios/       # gráficos da versão de terminal
└── web/              # versão web (Django)
    ├── settings.py   # configurações (aponta para o mesmo banco)
    ├── urls.py       # endereços das páginas
    ├── models.py     # classes que representam as tabelas
    ├── views.py      # calcula os totais da página de resumo
    ├── admin.py      # painel de administração
    └── resumo.html   # página de resumo
```

---

## 🚀 Como rodar

### 1. Clone o repositório

```bash
git clone https://github.com/lucaspuglise/Projeto-FinanControl.git
cd Projeto-FinanControl
```

### 2. Crie e ative um ambiente virtual

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Instale as bibliotecas

```bash
pip install -r requirements.txt
```

> No Linux, o Tkinter vem de um pacote do sistema: `sudo apt install python3-tk`.

### 4. Interface Tkinter (principal)

```bash
python src/interface.py
```

### 5. Tela de metas (Pygame)

Clique no botão **Metas animadas** da interface Tkinter, ou rode:

```bash
python src/metas_pygame.py
```

### 6. Versão web (Django)

```bash
cd src
python manage.py migrate          # só na primeira vez
python manage.py createsuperuser  # só na primeira vez: cria o login do painel
python manage.py runserver
```

Depois, abra no navegador:

- Resumo: http://127.0.0.1:8000/
- Painel de administração: http://127.0.0.1:8000/admin/

### 7. Versão de terminal

```bash
python src/main.py
```

---

## 📄 Documentação

A pasta [`docs/`](./docs/) tem o relatório, o diagrama de classes e as imagens do projeto.
