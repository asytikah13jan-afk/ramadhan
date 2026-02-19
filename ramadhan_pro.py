import streamlit as st
import json
import os

DATA_FILE = "ramadhan_users.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

data = load_data()

st.title("🌙 Ramadhan Tracker 1447 H")

username = st.text_input("Masukkan username")

if username:
    if username not in data:
        data[username] = {
            "puasa": [False]*30,
            "sholat_wajib": [False]*30,
            "dhuha": [False]*30,
            "tarawih": [False]*30,
            "tilawah": [""]*30,
            "talim": [""]*30,
            "sedekah": [""]*30
        }

    tabs = st.tabs([
        "Home",
        "Puasa",
        "Sholat Wajib",
        "Dhuha",
        "Tarawih",
        "Tilawah",
        "Ta'lim",
        "Sedekah"
    ])

    # HOME
    with tabs[0]:
        st.header("Ramadhan Tracker 1447 H")
        st.write("Bismillah. Jaga konsistensi.")

    # PUASA
    with tabs[1]:
        st.subheader("Puasa Day 1 - 30")
        for i in range(30):
            data[username]["puasa"][i] = st.checkbox(
                f"Hari {i+1}", 
                value=data[username]["puasa"][i],
                key=f"puasa_{i}"
            )

     # SHOLAT WAJIB
    with tabs[2]:
        st.subheader("Sholat Wajib")
        for i in range(30):
            data[username]["sholat_wajib"][i] = st.checkbox(
                f"Hari {i+1}",
                value=data[username]["sholat_wajib"][i],
                key=f"wajib_{i}"
            )

    # DHUHA
    with tabs[3]:
        st.subheader("Sholat Dhuha")
        for i in range(30):
            data[username]["dhuha"][i] = st.checkbox(
                f"Hari {i+1}",
                value=data[username]["dhuha"][i],
                key=f"dhuha_{i}"
            )

    # TARAWIH
    with tabs[4]:
        st.subheader("Sholat Tarawih")
        for i in range(30):
            data[username]["tarawih"][i] = st.checkbox(
                f"Hari {i+1}",
                value=data[username]["tarawih"][i],
                key=f"tarawih_{i}"
            )

    # TILAWAH
    with tabs[5]:
        st.subheader("Tilawah")
        for i in range(30):
            data[username]["tilawah"][i] = st.text_input(
                f"Hari {i+1}",
                value=data[username]["tilawah"][i],
                key=f"tilawah_{i}"
            )
    
    # TA'LIM
    with tabs[6]:
        st.subheader("Ta'lim / Menuntut Ilmu")
        for i in range(30):
            data[username]["talim"][i] = st.text_input(
                f"Hari {i+1} (Ustadz & Judul)",
                value=data[username]["talim"][i],
                key=f"talim_{i}"
            )

     # SEDEKAH
    with tabs[7]:
        st.subheader("Sedekah")
        for i in range(30):
            data[username]["sedekah"][i] = st.text_input(
                f"Hari {i+1}",
                value=data[username]["sedekah"][i],
                key=f"sedekah_{i}"
            )

    if st.button("Simpan Semua"):
        save_data(data)
        st.success("Data tersimpan untuk user ini.")

