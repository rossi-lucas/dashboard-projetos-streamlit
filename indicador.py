from tabelas import carregar_dados
import streamlit as st
import plotly.express  as px


base = carregar_dados()


tebela_finalizado = base[base["Status"].isin(["Finalizado", "Em andamento"])]
tabela_andamento = base.loc[base["Status"]=="Em andamento"]

qtde_finalizados = tebela_finalizado["Status"].count()
qtde_andamento = tabela_andamento["Status"].count()
qtde_total = base['Status'].count()

desconto_total = tebela_finalizado['Desconto Concedido'].sum()
total_negociado = tebela_finalizado["Valor Negociado"].sum()
total_orcado = tebela_finalizado["Valor Orçado"].sum()

esquerda, meio, direita = st.columns([1, 1, 1])

def indicadores(coluna, numero, texto, imagem):
    container = coluna.container(border=True)
    left, right = container.columns([1, 2])

    left.image(f"imagens\imagens\{imagem}")
    right.write(f"{texto}")
    right.write(f'{numero}')

indicadores(esquerda, qtde_total,"Oportunidades", "oportunidades.png")
indicadores(meio, qtde_finalizados, "Projetos fechados", "projetos_fechados.png")
indicadores(direita, qtde_andamento, "Em andamento", "em_andamento.png")
indicadores(esquerda, f"R$ {total_negociado:,.2f}".replace(",", "x").replace(".", ",").replace("x","."), "Total negociado", "total_pago.png")
indicadores(meio, f"R$ {total_orcado:,.2f}".replace(",", "x").replace(".", ",").replace("x","."), "Total orçado", "total_orcado.png")
indicadores(direita, f"R$ {desconto_total:,.2f}".replace(",", "x").replace(".", ",").replace("x","."), "Desconto total", "desconto.png")

funil = base[["Status", "Valor Negociado"]].groupby("Status", as_index=False).count()
funil = funil.rename(columns={"Valor Negociado": "Quantidade"}).sort_values(by="Quantidade", ascending=False)

grafico = px.funnel(
    funil,
    x="Quantidade",
    y="Status",
    color_discrete_sequence=["#2563EB"],
    height=400
)

grafico.update_traces(
    textfont_color="#FFFFFF",
    textfont_size=15,
    connector={"fillcolor": "rgba(255,255,255,0.08)"},
)

grafico.update_layout(yaxis_title="")
st.plotly_chart(grafico, use_container_width=True)