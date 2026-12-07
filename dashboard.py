import streamlit as st
import plotly.express as px
from tabelas import carregar_dados
import plotly.graph_objects as go

base = carregar_dados()
base["Data Chegada"] = base["Data Chegada"].dt.to_period("M")


esquerda, meio, direita = st.columns([1,1,1])

with esquerda:
    setor = st.selectbox("Setor", list(base["Setor"].unique()))

with meio:
    status = st.selectbox("Status", list(base["Status"].unique()))

base = base[(base["Setor"]==setor) & (base["Status"]==status)]

base = base.groupby("Data Chegada", as_index=False).sum(numeric_only=True).sort_values(by="Data Chegada", ascending=False)
base["Data Chegada"] = base["Data Chegada"].dt.to_timestamp()
base["Ano"] = base["Data Chegada"].dt.year

grafico = px.area(base, x="Data Chegada", y="Valor Negociado", markers=True)

grafico.update_traces(
    line_color="#4EA8DE",
    fillcolor="rgba(78, 168, 222, 0.25)",
    hovertemplate="Data: %{x|%d/%m/%Y}<br>Valor: R$ %{y:,.2f}<extra></extra>",
)

grafico.update_layout(
    hovermode="x unified",
    yaxis_tickprefix="R$ ",
    margin=dict(l=10, r=10, t=45, b=10),
)

container = st.container(border=True)



with container:
    st.plotly_chart(grafico)

    st.divider()
    
    
    esquerda, meio, direita = st.columns([1,1,1])

    
    esquerda.markdown("### :blue[Valor Orçado]")
    meio.markdown("### :blue[Valor Pago]")
    ano = direita.selectbox("Ano", base["Ano"].unique())

    base = base.loc[base["Ano"]==ano]
    
    esquerda.markdown(f"### :green[R$ {base["Valor Orçado"].sum():,.2f}]".replace(",", "x").replace(".", ",").replace("x","."))
    meio.markdown(f"###  :green[R$ {base["Valor Negociado"].sum():,.2f}]".replace(",", "x").replace(".", ",").replace("x","."))

    grafico = go.Figure(data=[
        go.Bar(name="Valor Orçado", x=base["Data Chegada"], y=base["Valor Orçado"]),
        go.Bar(name="Valor Pago", x=base["Data Chegada"], y=base["Valor Negociado"])
    ])

    grafico.update_layout(barmode="group", yaxis_tickprefix="R$ ")

    st.plotly_chart(grafico)
