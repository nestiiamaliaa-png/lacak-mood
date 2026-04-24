import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

st.set_page_config(page_title="Mood Tracker 🎧", page_icon="🎧", layout="centered")

st.title("🎧 Mood Tracker + Music Recommender")
st.markdown("Catat mood kamu tiap hari dan dapatkan rekomendasi lagu sesuai suasana hati 🎶")

# ======================
# DATABASE SEDERHANA LAGU
# ======================
music_recommendation = {
    "Senang": [
        "Vance Joy - Riptide",
        "The Beatles - Here Comes The Sun",
        "Tulus - Hati-Hati di Jalan"
    ],
    "Sedih": [
        "Adele - Someone Like You",
        "Nadin Amizah - Rumpang",
        "Keisya Levronka - Tak Ingin Usai"
    ],
    "Stres": [
        "Lofi Girl - Chill Beats",
        "Joji - Glimpse of Us",
        "Hindia - Secukupnya"
    ],
    "Biasa": [
        "Arctic Monkeys - 505",
        "Coldplay - Yellow",
        "Pamungkas - To The Bone"
    ]
}

# ======================
# SESSION DATA
# ======================
if "data" not in st.session_state:
    st.session_state.data = []

# ======================
# INPUT USER
# ======================
st.subheader("📝 Catat Mood Kamu")

date = datetime.now().strftime("%Y-%m-%d")

mood = st.selectbox("Pilih mood hari ini:", ["Senang", "Sedih", "Stres", "Biasa"])
activity = st.text_input("Apa yang kamu lakukan hari ini?")

if st.button("Simpan Mood"):
    st.session_state.data.append({
        "Tanggal": date,
        "Mood": mood,
        "Aktivitas": activity
    })
    st.success("Mood berhasil disimpan! 🎉")

# ======================
# REKOMENDASI LAGU
# ======================
if mood:
    st.subheader("🎶 Rekomendasi Lagu Untuk Kamu")
    for song in music_recommendation[mood]:
        st.write("•", song)

# ======================
# TAMPILKAN DATA
# ======================
if len(st.session_state.data) > 0:
    st.subheader("📊 Riwayat Mood Kamu")

    df = pd.DataFrame(st.session_state.data)
    st.dataframe(df)

    # ======================
    # VISUALISASI MOOD
    # ======================
    mood_count = df["Mood"].value_counts()

    fig, ax = plt.subplots()
    mood_count.plot(kind="bar", ax=ax)
    ax.set_title("Frekuensi Mood")
    ax.set_xlabel("Mood")
    ax.set_ylabel("Jumlah Hari")

    st.pyplot(fig)

# ======================
# RESET
# ======================
st.markdown("---")
if st.button("Reset Data"):
    st.session_state.data = []
    st.warning("Data telah direset")
