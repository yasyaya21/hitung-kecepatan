import streamlit as st

def hitung_kecepatan(jarak_km, waktu_jam):
    """Menghitung kecepatan rata-rata (km/jam)."""
    
    # Menghindari pembagian dengan nol
    if waktu_jam == 0:
        return 0  # Atau bisa return None dan ditangani di bawah
        
    kecepatan = jarak_km / waktu_jam
    return kecepatan

# --- Tampilan Aplikasi Streamlit ---

st.title("🚀 Kalkulator Kecepatan Rata-Rata")
st.markdown("Aplikasi sederhana untuk menghitung kecepatan rata-rata (km/jam).")

# Input dengan widget Streamlit
# 'min_value' memastikan nilai tidak negatif (jarak/waktu)
jarak = st.number_input(
    "Masukkan jarak yang ditempuh (km):", 
    min_value=0.0, 
    value=0.0, 
    step=0.1, 
    format="%.2f"
)

waktu = st.number_input(
    "Masukkan waktu tempuh (jam):", 
    min_value=0.0, 
    value=0.0, 
    step=0.1, 
    format="%.2f"
)

# Tombol untuk memicu perhitungan
if st.button("Hitung Kecepatan"):
    if waktu == 0:
        st.error("Waktu tempuh tidak boleh nol!")
    else:
        # Panggil fungsi
        hasil_kecepatan = hitung_kecepatan(jarak, waktu)

        # Output
        st.success(f"**Kecepatan rata-rata Anda adalah: {hasil_kecepatan:.2f} km/jam**")
        st.balloons()