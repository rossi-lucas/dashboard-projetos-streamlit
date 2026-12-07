# Hash&CO · Dashboard de Projetos

> Aplicação web em Streamlit, com login, que transforma uma planilha de projetos em indicadores, funil por status e gráficos de valor orçado × negociado.

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-app-FF4B4B?logo=streamlit&logoColor=white)
![Licença](https://img.shields.io/badge/licença-MIT-green)

## Sobre o projeto

Acompanhar dezenas de oportunidades em uma planilha dificulta enxergar quanto está sendo fechado, quanto foi dado de desconto e em que etapa cada projeto está. Este app lê a base `base.xlsx` (2.633 projetos, de jan/2016 a ago/2019, em 8 setores) e mostra tudo em um painel simples de navegar. O acesso é protegido por login, e só administradores podem cadastrar novos usuários.

## Funcionalidades

- **Login** com e-mail e senha (senhas guardadas com hash e sessão por cookie de 30 dias)
- **Página inicial** com saudação personalizada ("Bem-vindo" / "Bem-vinda") pelo nome do usuário
- **Indicadores**: 6 cards (oportunidades, projetos fechados, em andamento, total negociado, total orçado e desconto total) e um **funil por status**
- **Dashboard**: filtros por setor e status, gráfico de área do valor negociado por mês e comparação de valor orçado × pago por ano
- **Cadastro de usuários** disponível apenas para administradores

## Tecnologias

- [Python](https://www.python.org/) 3.12+
- [Streamlit](https://streamlit.io/) e [streamlit-authenticator](https://github.com/mkhorasani/Streamlit-Authenticator)
- [Pandas](https://pandas.pydata.org/) e openpyxl (leitura do Excel)
- [Plotly](https://plotly.com/python/) (gráficos)
- [SQLAlchemy](https://www.sqlalchemy.org/) + SQLite (usuários)
- gender-guesser-br (saudação por nome)

## Como instalar e rodar

```bash
# 1. Clone o repositório
git clone https://github.com/SEU_USUARIO/dashboard-projetos-streamlit.git
cd dashboard-projetos-streamlit

# 2. Crie e ative um ambiente virtual
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux/macOS

# 3. Instale as dependências
pip install -r requirements.txt
```

**Crie o primeiro usuário administrador.** Abra o arquivo `criar_admin.py`, troque nome, e-mail e senha pelos seus e rode:

```bash
python criar_admin.py
```

**Inicie o app:**

```bash
streamlit run site.py
```

Depois, entre com o e-mail e a senha do administrador. No menu **Conta → Criar Conta** você cadastra os demais usuários.

## Dados utilizados

O arquivo `base.xlsx` precisa ficar na raiz do projeto, com estas colunas:

| Coluna | Descrição |
|---|---|
| Código Projeto | Identificador (ex.: `PA-0001`) |
| Setor | TI, Marketing, Comercial, Financeiro, Logística, Compras, Produção ou RH |
| Valor Orçado | Valor inicialmente orçado |
| Valor Negociado | Valor final negociado |
| Desconto Concedido | Desconto dado ao cliente |
| Data Chegada / Data Início / Data Termino | Datas do projeto |
| Status | Prospecção, Em negociação, Aguardando NF, Em andamento ou Finalizado |

## Estrutura de pastas

```
.
├── site.py            # ponto de entrada: login e navegação
├── hash_CO.py         # página inicial
├── indicador.py       # cards de indicadores e funil
├── dashboard.py       # gráficos por setor, status e ano
├── criar_conta.py     # cadastro de usuários (somente admin)
├── criar_admin.py     # cria o primeiro administrador
├── models.py          # modelo de usuário e conexão com o SQLite
├── tabelas.py         # leitura e cache da base.xlsx
├── base.xlsx          # dados dos projetos
├── requirements.txt
├── Database/          # o banco meubanco.db é criado aqui (não vai para o Git)
└── imagens/imagens/   # ícones dos cards e imagem da página inicial
```

## Próximos passos

- [ ] Tornar os caminhos de imagens e do banco independentes de sistema operacional (hoje usam `\`, então o app roda no Windows)
- [ ] Mover a chave do cookie para `st.secrets`
- [ ] Ordenar o funil pela sequência real das etapas

## Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE).

## Autor

Lucas Rossi Pereira · [github.com/rossi-lucas](https://github.com/rossi-lucas)
