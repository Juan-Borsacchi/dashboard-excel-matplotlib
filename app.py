import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import io

st.set_page_config(page_title = "Dashboard Excel com Matplotlib",layout = "wide")

st.title("Dashboard de Análise de dados com Matplotlib")

uploaded_file = st.file_uploader("Faça upload do arquivo Excel(xlsx) ou CSV",type = ["xlsx","csv"])

if uploaded_file:
    # leitura do arquivo
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
        df['Data'] = pd.to_datetime(df['Data'], format = '%d/%m/%Y')
    else:
        df = pd.read_excel(uploaded_file)
        df['Data'] = pd.to_datetime(df['Data'], format = '%d/%m/%Y')

    st.subheader("Dados Brutos")
    st.dataframe(df,use_container_width = True)

    st.subheader("Estatísticas")
    st.write(df.describe())

    # opções de gráfico
    st.subheader("Gráfico Personalizado")
    colunas = df.columns.tolist()
    col_X = st.selectbox("Eixo X", colunas)
    col_Y = st.selectbox("Eixo Y(numérico)",df.select_dtypes(include = 'number').columns.tolist())
    tipo_grafico = st.selectbox("Tipo de Gráfico", ["Barra", "Linha", "Pizza"])

    fig, ax = plt.subplots(figsize = (10,5))

    if tipo_grafico == "Barra":
        df.groupby(col_X)[col_Y].sum().plot(kind = "bar", ax = ax, color = "skyblue")
        ax.set_ylabel(col_Y)
        ax.set_title(f"{col_Y} por {col_X}")

    elif tipo_grafico == "Linha":
        df.groupby(col_X)[col_Y].sum().plot(kind = "line", ax = ax, marker = 'o')
        ax.set_ylabel(col_Y)
        ax.set_title(f"{col_Y} por {col_X}")

    elif tipo_grafico == "Pizza":
        valores = df.groupby(col_X)[col_Y].sum()
        valores.plot(kind = "pie", ax = ax, autopct = "%1.1f%%", startangle = 90)
        ax.set_ylabel("")
        ax.set_title(f"{col_Y} por {col_X}")

    st.pyplot(fig)

    # download do gráfico
    buffer = io.BytesIO()
    fig.savefig(buffer,format = 'png')
    st.download_button("Baixar Gráfico como PNG",data = buffer.getvalue(), file_name = "Grafico_" + uploaded_file.name.replace(".xlsx",".png"),mime = "imagem/png")

    fig.savefig(buffer, format = 'jpg')
    st.download_button("Baixar Gráfico como JPG", data = buffer.getvalue(), file_name = "Grafico_" + uploaded_file.name.replace(".xlsx",".png") + ".jpg", mime = "image/jpg")

    fig.savefig(buffer, format = 'pdf')
    st.download_button("Baixar Gráfico como PDF", data = buffer.getvalue(), file_name = "Grafico_" + uploaded_file.name.replace(".xlsx",".png") + ".pdf", mime = "application/pdf")
    st.success("Gráfico gerado com sucesso!")
