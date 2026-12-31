"analisa pertemuan 5 tentang Feature Addition.py"

import streamlit as st
import pandas as pd

st.title("Cek Judul dan Status SKP")

#1. membaca file excel
df = pd.read_excel("data_skp.xlsx")

#2. membuat kolom status (nilai default: Lulus)
df["status"] = "Lulus"

#3. Membuat kolom status_judul (cek apakah judul kosong atau ada)
df["status_judul"] = df["JUDUL"].apply(
    lambda x: "Judul Kosong" if pd.isnull(x) or x == "" else "Ada Judul"
)

#4. tampilkan isi dataframe di Streamlit
st.subheader("Data SKP")
st.dataframe(df)