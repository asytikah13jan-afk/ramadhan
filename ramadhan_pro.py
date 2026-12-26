import json
import os

import streamlit as st

OLD_FILE = "ramadhan_users.json"
DATA_FILE = "ramadhan_users_v2.json"

st.set_page_config(page_title="Ramadhan Tracker 1447 H", page_icon="🌙", layout="wide")
st.markdown("""<style>
.stApp{background:radial-gradient(circle at 80% 0%,#3b1d6e,#0b1640 45%,#050b24);color:#f4f1ff}
.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp label{color:#f4f1ff}
header[data-testid="stHeader"]{background:transparent}
.hero{border:1px solid #37e6d0;border-radius:40px 40px 10px 10px;padding:24px;text-align:center;
background:linear-gradient(120deg,#0f766e66,#7c3aed66);box-shadow:0 0 30px #37e6d055}
.hero h1{color:#ffd86b!important;text-shadow:0 0 18px #ffd86b88}
[data-testid="stMetric"]{background:#ffffff0d;border:1px solid #a78bfa88;border-radius:18px;padding:14px}
[data-testid="stMetricValue"],[data-testid="stMetricLabel"] p{color:#ffd86b}
.stButton button{background:linear-gradient(90deg,#ffd86b,#37e6d0);border:0;border-radius:30px}
.stButton button p{color:#07102e!important;font-weight:700}
</style>
<div class="hero"><h1>🌙 Ramadhan Tracker 1447 H ✨</h1><p>Bismillah. Pelan-pelan asal istiqomah 🕌</p></div>
""", unsafe_allow_html=True)

SURAH = """Al-Fatihah:7,Al-Baqarah:286,Ali 'Imran:200,An-Nisa:176,Al-Ma'idah:120,Al-An'am:165,Al-A'raf:206,Al-Anfal:75,At-Taubah:129,Yunus:109,Hud:123,Yusuf:111,Ar-Ra'd:43,Ibrahim:52,Al-Hijr:99,An-Nahl:128,Al-Isra:111,Al-Kahf:110,Maryam:98,Taha:135,Al-Anbiya:112,Al-Hajj:78,Al-Mu'minun:118,An-Nur:64,Al-Furqan:77,Asy-Syu'ara:227,An-Naml:93,Al-Qasas:88,Al-'Ankabut:69,Ar-Rum:60,Luqman:34,As-Sajdah:30,Al-Ahzab:73,Saba':54,Fatir:45,Yasin:83,As-Saffat:182,Sad:88,Az-Zumar:75,Ghafir:85,Fussilat:54,Asy-Syura:53,Az-Zukhruf:89,Ad-Dukhan:59,Al-Jasiyah:37,Al-Ahqaf:35,Muhammad:38,Al-Fath:29,Al-Hujurat:18,Qaf:45,Az-Zariyat:60,At-Tur:49,An-Najm:62,Al-Qamar:55,Ar-Rahman:78,Al-Waqi'ah:96,Al-Hadid:29,Al-Mujadalah:22,Al-Hasyr:24,Al-Mumtahanah:13,As-Saff:14,Al-Jumu'ah:11,Al-Munafiqun:11,At-Tagabun:18,At-Talaq:12,At-Tahrim:12,Al-Mulk:30,Al-Qalam:52,Al-Haqqah:52,Al-Ma'arij:44,Nuh:28,Al-Jinn:28,Al-Muzzammil:20,Al-Muddassir:56,Al-Qiyamah:40,Al-Insan:31,Al-Mursalat:50,An-Naba':40,An-Nazi'at:46,'Abasa:42,At-Takwir:29,Al-Infitar:19,Al-Mutaffifin:36,Al-Insyiqaq:25,Al-Buruj:22,At-Tariq:17,Al-A'la:19,Al-Gasyiyah:26,Al-Fajr:30,Al-Balad:20,Asy-Syams:15,Al-Lail:21,Ad-Duha:11,Asy-Syarh:8,At-Tin:8,Al-'Alaq:19,Al-Qadr:5,Al-Bayyinah:8,Az-Zalzalah:8,Al-'Adiyat:11,Al-Qari'ah:11,At-Takasur:8,Al-'Asr:3,Al-Humazah:9,Al-Fil:5,Quraisy:4,Al-Ma'un:7,Al-Kausar:3,Al-Kafirun:6,An-Nasr:3,Al-Lahab:5,Al-Ikhlas:4,Al-Falaq:5,An-Nas:6"""
AYAT = {n: int(a) for n, a in (s.rsplit(":", 1) for s in SURAH.split(","))}
WAJIB = ["Subuh", "Dzuhur", "Ashar", "Maghrib", "Isya"]
STATUS = ["Belum diisi", "Puasa", "Berhalangan (haid/nifas)", "Sakit / safar", "Tidak puasa"]


def load_data():
    for path in (DATA_FILE, OLD_FILE):
        if os.path.exists(path):
            with open(path) as f:
                return json.load(f)
    return {}


def save_data(d):
    with open(DATA_FILE, "w") as f:
        json.dump(d, f)


def hari_baru(old, i):
    def ambil(k, default):
        return old.get(k, [default] * 30)[i]
    return {
        "puasa": "Puasa" if ambil("puasa", False) else "Belum diisi",
        "wajib": WAJIB[:] if ambil("sholat_wajib", False) else [],
        "dhuha": ambil("dhuha", False), "tarawih": ambil("tarawih", False),
        "tilawah": [], "catatan_tilawah": ambil("tilawah", ""),
        "ustadz": "", "judul": ambil("talim", ""),
        "nominal": 0, "sedekah": ambil("sedekah", ""), "dzikir": 0,
    }


data = load_data()
u = st.text_input("👤 Masukkan username").strip()
if not u:
    st.stop()
if "hari" not in data.get(u, {}):
    old = data.get(u, {})
    data[u] = {"hari": [hari_baru(old, i) for i in range(30)]}
semua = data[u]["hari"]

i = st.selectbox("📅 Ramadhan hari ke-", range(30), format_func=lambda x: str(x + 1))
h = semua[i]
k = f"{u}_{i}_"
ringkasan = st.container()
tabs = st.tabs(["🌙 Puasa & Sholat", "📖 Tilawah", "🕌 Ta'lim", "💝 Sedekah", "📿 Dzikir"])

with tabs[0]:
    h["puasa"] = st.radio("Status puasa", STATUS, STATUS.index(h["puasa"]), key=k + "p", horizontal=True)
    halangan = h["puasa"].startswith("Berhalangan")
    if halangan:
        st.info("🌸 Sholat libur dulu. Pahala tetap bisa dikejar lewat dzikir, doa, sedekah, dan kajian.")
    else:
        h["wajib"] = [s for s in WAJIB if st.checkbox(s, s in h["wajib"], key=k + s)]
        h["dhuha"] = st.checkbox("☀️ Dhuha", h["dhuha"], key=k + "dh")
        h["tarawih"] = st.checkbox("🌌 Tarawih", h["tarawih"], key=k + "tw")

with tabs[1]:
    surah = st.selectbox("Nama surat", list(AYAT), key=k + "surah")
    x, y = st.columns(2)
    dari = x.number_input("Dari ayat", 1, AYAT[surah], 1, key=k + surah + "d")
    sampai = y.number_input("Sampai ayat", 1, AYAT[surah], AYAT[surah], key=k + surah + "s")
    if st.button("✨ Tambah tilawah", key=k + "add"):
        if sampai >= dari:
            h["tilawah"].append([surah, dari, sampai])
        else:
            st.error("Ayat akhir jangan lebih kecil dari ayat awal.")
    for n, (s, a, b) in enumerate(h["tilawah"]):
        x, y = st.columns([5, 1])
        x.write(f"📖 {s}: ayat {a}–{b}")
        if y.button("Hapus", key=f"{k}del{n}"):
            h["tilawah"].pop(n)
            save_data(data)
            st.rerun()
    if h["catatan_tilawah"]:
        st.caption("Catatan lama:")
        st.text(h["catatan_tilawah"])

with tabs[2]:
    h["ustadz"] = st.text_input("👳 Nama ustadz/ustadzah", h["ustadz"], key=k + "u")
    h["judul"] = st.text_input("📌 Judul kajian", h["judul"], key=k + "j")

with tabs[3]:
    st.subheader("🤲 Sedikit dari kamu, berarti banyak buat mereka")
    h["sedekah"] = st.text_area("💌 Buat siapa, dan doa apa yang kamu titipkan?", h["sedekah"], key=k + "se")
    h["nominal"] = st.number_input("Nominal (Rp, boleh 0 kalau berupa tenaga)", 0, value=h["nominal"], step=1000, key=k + "n")

with tabs[4]:
    if st.button("📿 Tambah 1 dzikir", key=k + "dz"):
        h["dzikir"] += 1
    if st.button("🔄 Reset", key=k + "rs"):
        h["dzikir"] = 0
    st.metric("Hitungan hari ini", h["dzikir"])

with ringkasan:
    puasa = sum(d["puasa"] == "Puasa" for d in semua)
    a, b, c, d_ = st.columns(4)
    a.metric("🌙 Puasa", f"{puasa}/30")
    b.metric("📝 Perlu diganti", sum(d["puasa"] in STATUS[2:] for d in semua))
    c.metric("📖 Ayat dibaca", sum(t[2] - t[1] + 1 for d in semua for t in d["tilawah"]))
    d_.metric("💝 Sedekah", f"Rp{sum(d['nominal'] for d in semua):,}".replace(",", "."))
    st.progress(puasa / 30)

save_data(data)
st.caption("✅ Tersimpan otomatis")