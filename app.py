import os
import shutil
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Organizador de Arquivos", page_icon="📂", layout="wide")
st.markdown("<h1 style='text-align: center; color: #4B8BBE;'>📂 Organizador de Arquivos</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #306998;'>Organize seus arquivos com botão, histórico e gráfico de distribuição</p>", unsafe_allow_html=True)

PASTA_ORIGEM = st.text_input("Digite o caminho da pasta:", "C:\\Users\\alunos\\Downloads")

TIPOS = {
    "Imagens 🖼️": [".png", ".jpg", ".jpeg", ".gif"],
    "PDFs 📄": [".pdf"],
    "Videos 🎬": [".mp4", ".mov", ".avi"],
    "Planilhas 📊": [".xlsx", ".xls", ".csv"],
    "Documentos 📝": [".docx", ".txt"],
}

def organizar():
    arquivos_movidos = []
    contagem = {tipo:0 for tipo in TIPOS.keys()}
    contagem["Outros 📁"] = 0

    for arquivo in os.listdir(PASTA_ORIGEM):
        caminho = os.path.join(PASTA_ORIGEM, arquivo)
        if os.path.isdir(caminho):
            continue
        _, ext = os.path.splitext(arquivo)
        movido = False
        for pasta, extensoes in TIPOS.items():
            if ext.lower() in extensoes:
                destino = os.path.join(PASTA_ORIGEM, pasta)
                os.makedirs(destino, exist_ok=True)
                shutil.move(caminho, os.path.join(destino, arquivo))
                arquivos_movidos.append(f"{arquivo} → {pasta}")
                contagem[pasta] += 1
                movido = True
                break
        if not movido:
            destino = os.path.join(PASTA_ORIGEM, "Outros 📁")
            os.makedirs(destino, exist_ok=True)
            shutil.move(caminho, os.path.join(destino, arquivo))
            arquivos_movidos.append(f"{arquivo} → Outros 📁")
            contagem["Outros 📁"] += 1

    return arquivos_movidos, contagem

if st.button("🚀 Organizar Agora"):
    with st.spinner("Organizando arquivos..."):
        resultado, contagem = organizar()
    st.success(f"✅ Organização concluída! {len(resultado)} arquivos movidos.")

    st.markdown("### 📜 Histórico de arquivos movidos:")
    for item in resultado:
        st.write(f"- {item}")

    st.markdown("### 📊 Distribuição de arquivos por tipo")
    tipos = list(contagem.keys())
    valores = list(contagem.values())
    fig = px.pie(names=tipos, values=valores, title="Distribuição de Arquivos", hole=0.4)
    st.plotly_chart(fig, use_container_width=True)