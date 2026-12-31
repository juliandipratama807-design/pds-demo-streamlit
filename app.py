import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import folium
from streamlit_folium import st_folium

df = pd.read_excel("data_skp.xlsx")

# Praktikum 2
st.title("Cek Judul dan Status SKP")
data = df.copy()
data["status"] = "Lulus"
data["status_judul"] = data["JUDUL"].apply(
    lambda x: "Judul Kosong" if pd.isnull(x) or x == "" else "Ada Judul"
)
st.subheader("Data SKP")
st.dataframe(data)

# Praktikum 3
st.title("Contoh Integrasi Folium + Streamlit")
m = folium.Map(location=[-2.5489, 118.0149], zoom_start=5)
st_folium(m, width=700, height=500)

# Praktikum 4
st.title("Pie Chart Keilmuan SKP")
grouped = df.groupby("keilmuan")["JUDUL"].count().reset_index()
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(grouped["JUDUL"], labels=grouped["keilmuan"], autopct="%1.1f%%", startangle=90)
ax.set_title("Proporsi Judul Penelitian Berdasarkan Keilmuan")
st.pyplot(fig)
st.subheader("Tabel Data Per Keilmuan")
st.dataframe(grouped)
