import streamlit as st
from datetime import datetime, date, time
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

st.set_page_config(
    page_title="Konversi Zona Waktu",
    page_icon="🌍",
    layout="wide"
)

st.markdown("""
<style>
    .main {background: linear-gradient(135deg, #f5f7ff 0%, #eef5ff 100%);}
    .block-container {padding-top: 2rem; padding-bottom: 2rem;}
    .hero {
        padding: 1.5rem; border-radius: 18px;
        background: linear-gradient(120deg, #123b72, #2468b4);
        color: white; margin-bottom: 1rem;
    }
    .hero h1 {color: white; margin-bottom: .3rem;}
    .time-card {
        background: white; padding: 1rem; border-radius: 14px;
        border: 1px solid #dce6f5; box-shadow: 0 3px 12px #163b6810;
        min-height: 120px;
    }
    .time-value {font-size: 1.55rem; font-weight: 750; color: #174b83;}
    .muted {color: #63748b; font-size: .9rem;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>🌍 Time Zone Converter</h1>
  <div>Simulasi konversi waktu Indonesia dan berbagai negara di dunia</div>
</div>
""", unsafe_allow_html=True)

ZONES = {
    "WIB — Jakarta (UTC+7)": "Asia/Jakarta",
    "WITA — Makassar (UTC+8)": "Asia/Makassar",
    "WIT — Jayapura (UTC+9)": "Asia/Jayapura",
    "Singapore": "Asia/Singapore",
    "Kuala Lumpur": "Asia/Kuala_Lumpur",
    "Bangkok": "Asia/Bangkok",
    "Tokyo": "Asia/Tokyo",
    "Seoul": "Asia/Seoul",
    "Dubai": "Asia/Dubai",
    "London": "Europe/London",
    "Paris": "Europe/Paris",
    "Berlin": "Europe/Berlin",
    "New York": "America/New_York",
    "Los Angeles": "America/Los_Angeles",
    "Sydney": "Australia/Sydney",
    "Auckland": "Pacific/Auckland",
    "UTC": "UTC",
}

def zone_label(zone_name):
    now = datetime.now(ZoneInfo(zone_name))
    offset = now.strftime("%z")
    offset = f"UTC{offset[:3]}:{offset[3:]}"
    return offset

st.markdown("**Nama: MASYKURILLAH AKBAR**  \n**Nomor Absen: 49**")
st.subheader("⏱️ Konversi waktu")
left, right = st.columns(2)
with left:
    source_label = st.selectbox("Zona waktu asal", list(ZONES.keys()), index=0)
with right:
    target_label = st.selectbox("Konversi ke", list(ZONES.keys()), index=1)

c1, c2 = st.columns(2)
with c1:
    chosen_date = st.date_input("Pilih tanggal", value=date.today())
with c2:
    chosen_time = st.time_input("Pilih jam", value=datetime.now().replace(second=0, microsecond=0).time())

source_zone = ZoneInfo(ZONES[source_label])
target_zone = ZoneInfo(ZONES[target_label])

try:
    source_datetime = datetime.combine(chosen_date, chosen_time).replace(tzinfo=source_zone)
    converted_datetime = source_datetime.astimezone(target_zone)

    st.markdown("---")
    result_col1, result_col2 = st.columns(2)
    with result_col1:
        st.markdown(f"""
        <div class="time-card">
          <div class="muted">Waktu asal · {source_label}</div>
          <div class="time-value">{source_datetime.strftime('%H:%M:%S')}</div>
          <div>{source_datetime.strftime('%A, %d %B %Y')}</div>
          <div class="muted">{zone_label(ZONES[source_label])}</div>
        </div>
        """, unsafe_allow_html=True)
    with result_col2:
        st.markdown(f"""
        <div class="time-card">
          <div class="muted">Waktu hasil · {target_label}</div>
          <div class="time-value">{converted_datetime.strftime('%H:%M:%S')}</div>
          <div>{converted_datetime.strftime('%A, %d %B %Y')}</div>
          <div class="muted">{zone_label(ZONES[target_label])}</div>
        </div>
        """, unsafe_allow_html=True)

    difference = (converted_datetime.utcoffset() - source_datetime.utcoffset()).total_seconds() / 3600
    if difference > 0:
        difference_text = f"{target_label} lebih cepat {difference:g} jam."
    elif difference < 0:
        difference_text = f"{target_label} lebih lambat {abs(difference):g} jam."
    else:
        difference_text = "Kedua zona waktu menunjukkan selisih 0 jam."
    st.info("💡 " + difference_text)
except (ZoneInfoNotFoundError, ValueError) as error:
    st.error(f"Tidak dapat melakukan konversi waktu: {error}")

st.markdown("---")
st.subheader("🕒 Waktu saat ini di berbagai wilayah")
current_columns = st.columns(3)
current_places = [
    ("WIB", "Asia/Jakarta", "Jakarta"),
    ("WITA", "Asia/Makassar", "Makassar"),
    ("WIT", "Asia/Jayapura", "Jayapura"),
]
for col, (short_name, zone, city) in zip(current_columns, current_places):
    current = datetime.now(ZoneInfo(zone))
    with col:
        st.markdown(f"""
        <div class="time-card">
          <b>{short_name} · {city}</b>
          <div class="time-value">{current.strftime('%H:%M:%S')}</div>
          <div class="muted">{current.strftime('%d-%m-%Y')}</div>
          <div class="muted">{zone_label(zone)}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")
st.subheader("📚 Informasi zona waktu Indonesia")
st.markdown("""
| Zona | Wilayah | Selisih dari UTC |
|---|---|---:|
| WIB | Sumatra, Jawa, Kalimantan Barat dan Tengah | UTC+7 |
| WITA | Bali, Nusa Tenggara, Sulawesi, Kalimantan Selatan, Timur dan Utara | UTC+8 |
| WIT | Maluku dan Papua | UTC+9 |
""")

with st.expander("Tentang aplikasi"):
    st.write(
        "Aplikasi ini dibuat untuk tugas PTI 12 nomor absen 49. "
        "Aplikasi menggunakan Python, Streamlit, dan database zona waktu "
        "IANA (ZoneInfo) untuk mengubah waktu antarwilayah."
    )
st.caption("Tugas PTI 12 · MASYKURILLAH AKBAR · Nomor Absen 49")
