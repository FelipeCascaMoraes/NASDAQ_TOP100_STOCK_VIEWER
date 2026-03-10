import streamlit as st
import pandas as pd
import os 
import plotly.express as px
import plotly.graph_objects as go


st.set_page_config(page_title="NASDAQ Analytics", layout="wide") 


@st.cache_data
def carregar_dados(pasta):
    arquivos_csv = [f for f in os.listdir(pasta) if f.endswith('.csv')]
    lista_dfs = []
    for arquivo in arquivos_csv:
        caminho_completo = os.path.join(pasta, arquivo)
        df_temp = pd.read_csv(caminho_completo)
        df_temp['Stock'] = arquivo.replace('.csv', '')
        df_temp['date'] = pd.to_datetime(df_temp['date'])
        lista_dfs.append(df_temp)
    return pd.concat(lista_dfs, ignore_index=True)


caminho_pasta = "archive"
df_stocks = carregar_dados(caminho_pasta)


st.sidebar.header("Configurações de Filtro")


lista_tickers = sorted(df_stocks["Stock"].unique())
acao_selecionada = st.sidebar.selectbox("Selecione o Ticker", lista_tickers)


df_individual = df_stocks[df_stocks["Stock"] == acao_selecionada].sort_values("date")

p_min_abs = float(df_individual["low"].min())
p_max_abs = float(df_individual["high"].max())

faixa_preco = st.sidebar.slider(
    "Filtrar por Faixa de Preço (US$)",
    min_value=p_min_abs,
    max_value=p_max_abs,
    value=(p_min_abs, p_max_abs), 
    step=0.10
)


df_final = df_individual[
    (df_individual["low"] >= faixa_preco[0]) & 
    (df_individual["high"] <= faixa_preco[1])
]


st.title(f"Visualizador NASDAQ: {acao_selecionada}")


# --- MÉTRICAS ---
col_m1, col_m2, col_m3 = st.columns(3)

ultimo_preco = df_final['close'].iloc[-1] if not df_final.empty else 0
maior_alta = df_final['high'].max() if not df_final.empty else 0

col_m1.metric("Último Fechamento", f"US$ {ultimo_preco:.2f}")
col_m2.metric("Máxima no Período", f"US$ {maior_alta:.2f}")

# Verifica se 'volume' existe no DataFrame para não dar erro
if 'volume' in df_final.columns:
    volume_medio = df_final['volume'].mean()
    col_m3.metric("Volume Médio", f"{volume_medio:,.0f}")
elif 'Volume' in df_final.columns: # Tenta com V maiúsculo
    volume_medio = df_final['Volume'].mean()
    col_m3.metric("Volume Médio", f"{volume_medio:,.0f}")
else:
    col_m3.metric("Volume", "N/A") # Se não existir, mostra N/A


if not df_final.empty:
    fig_candle = go.Figure(data=[go.Candlestick(
        x=df_final['date'],
        open=df_final['open'],
        high=df_final['high'],
        low=df_final['low'],
        close=df_final['close'],
        increasing_line_color='#26a69a', 
        decreasing_line_color='#ef5350' 
    )])

    fig_candle.update_layout(
        title=f"Gráfico de Velas - {acao_selecionada}",
        xaxis_rangeslider_visible=False,
        height=450,
        template="plotly_dark" 
    )
    st.plotly_chart(fig_candle, use_container_width=True)
else:
    st.error("Nenhum dado encontrado para esta faixa de preço.")


st.subheader("Histórico Detalhado")
st.dataframe(df_final, use_container_width=True, height=300)


st.caption("Nota: Este dashboard é um projeto educacional. Dados baseados em arquivos CSV históricos.")