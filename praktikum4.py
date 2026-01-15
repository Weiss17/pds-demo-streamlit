import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Pie Chart Keilmuan SKP")

# 1. Membaca file Excel
# Pastikan file excel ada di folder yang sama
df = pd.read_excel("data_skp_2.xlsx")

# 2. Group berdasarkan keilmuan
# Pastikan nama kolom 'keilmuan' dan 'JUDUL' di Excel sudah benar (case-sensitive)
grouped = df.groupby("keilmuan")["JUDUL"].count().reset_index()

labels = grouped["keilmuan"]
values = grouped["JUDUL"]

# 3. Plot Pie Chart
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(values, labels=labels, autopct='%1.1f%%', startangle=90)
ax.set_title("Proporsi Judul Penelitian Berdasarkan Keilmuan")

# 4. Tampilkan ke Streamlit
st.pyplot(fig)

# 5. Tampilkan tabel datanya juga
st.subheader("Tabel Data Per Keilmuan")
st.dataframe(grouped)