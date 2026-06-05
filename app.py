import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🔍 Log Analyzer Pro")
st.markdown("### Analyse avancée de vos fichiers de logs")

uploaded_file = st.file_uploader("Chargez votre fichier log", type=["log", "txt", "json"])

if uploaded_file:
    st.success("Fichier chargé ! (Simulation)")
    # Simulation de données
    data = pd.DataFrame({
        'IP': ['192.168.1.1', '10.0.0.5', '172.16.0.1'],
        'Status': [200, 404, 500],
        'Time': [0.12, 0.45, 1.23]
    })
    st.dataframe(data)
    fig = px.bar(data, x='IP', y='Time', title="Temps de réponse par IP")
    st.plotly_chart(fig)