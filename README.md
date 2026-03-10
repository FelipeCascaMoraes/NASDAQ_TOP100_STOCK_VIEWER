# 📈 NASDAQ Stock Viewer

Este é um dashboard interativo para análise das 100 principais ações da NASDAQ. O projeto consolida múltiplos arquivos de dados históricos e permite uma visualização técnica detalhada através de gráficos de velas (Candlestick) e métricas de mercado.

## 🚀 Funcionalidades
- **Consolidação de Dados:** Leitura e unificação de 100 arquivos CSV individuais.
- **Filtros Inteligentes:** Seleção por Ticker e ajuste dinâmico de faixa de preço via Sidebar.
- **Análise Visual:** Gráficos de Candlestick interativos com foco em análise técnica.
- **Métricas Reativas:** Exibição de Último Fechamento, Máxima Histórica e Volume Médio.

## 🛠️ Tecnologias Utilizadas
- [Python](https://www.python.org/)
- [Streamlit](https://streamlit.io/) (Interface Web)
- [Pandas](https://pandas.pydata.org/) (Manipulação de Dados)
- [Plotly](https://plotly.com/python/) (Gráficos Interativos)

## 📚 Créditos e Fontes
- **Dados:** O dataset utilizado foi extraído do **[Kaggle](https://www.kaggle.com/)**, contendo o histórico de preços das stocks da NASDAQ.
- **Inspiração:** A lógica de estrutura do dashboard e a base do aprendizado foram adaptadas de um projeto da **Asimov Academy**, onde o conceito original utilizava dados de livros da Amazon.

## ⚙️ Como rodar o projeto
1. Clone o repositório:
   `git clone https://github.com/SEU_USUARIO/NOME_DO_REPO.git`
2. Instale as dependências:
   `pip install -r requirements.txt`
3. Execute o Streamlit:
   `streamlit run Stocks.py`

---
*Nota: Este projeto possui fins exclusivamente educacionais e não constitui recomendação de investimento.*
