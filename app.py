"""
=========================================================
AXIORA AI
=========================================================
Sistem Antarmuka Cerdas Berbasis Web Streamlit Pro.
Optimasi Layout Kontainer 2 Tingkat, Bebas Overlapping,
Akselerasi Pengolahan Objek Gambar Kompleks.

Author  : Kelompok 1
Version : 7.9 (Super Clean - Text Only Chat Input Edition)
=========================================================
"""

import os
import sys
import base64
from pathlib import Path
import streamlit as st
from PIL import Image

# Resolusi Path Modul Utama Kelompok 1
root_path = Path(__file__).resolve().parent
if str(root_path) not in sys.path:
    sys.path.insert(0, str(root_path))

# Mengambil fungsi dari file modular terpisah
from cnn_model import prediksi_penyakit_daun
from bot_service import kirim_pertanyaan_ke_cloud

# =========================================================
# 1. THEME INTERFACE ENGINE - DARK PREMIUM STYLING (GLASSMORPHISM)
# =========================================================
st.set_page_config(
    page_title="Axiora AI", 
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom Injection CSS Masterclass Edition - FORCED CLEANUP
st.markdown("""
    <style>
    /* Reset & Background Base */
    .stApp {
        background-color: #0A0E17 !important;
    }
    
    /* Header & Typography Glow Accent */
    .main-title {
        font-family: 'Inter', 'Segoe UI', -apple-system, sans-serif;
        font-weight: 800;
        font-size: 3rem;
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 5px;
        letter-spacing: -0.5px;
    }
    .sub-title {
        text-align: center;
        color: #70889E;
        font-size: 1.15rem;
        font-weight: 400;
        margin-bottom: 35px;
    }
    
    /* Premium Containers (Cards) */
    div[data-testid="stBlock"] {
        background: #111827 !important;
        border: 1px solid #1F2937 !important;
        border-radius: 16px !important;
        padding: 24px !important;
        box-shadow: 0 4px 20px rgba(0,0,0,0.25) !important;
    }
    
    /* KPI Metrics Matrix Grid Styles */
    .metric-container {
        display: flex;
        gap: 15px;
        margin-bottom: 25px;
    }
    .metric-card {
        flex: 1;
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 15px;
        text-align: center;
    }
    .metric-card.sehat { border-left: 4px solid #00FF88; }
    .metric-card.sakit { border-left: 4px solid #FF4A4A; }
    .metric-card.total { border-left: 4px solid #00F2FE; }
    
    .metric-val {
        font-size: 1.8rem;
        font-weight: 700;
        margin: 0;
    }
    .metric-lbl {
        font-size: 0.85rem;
        color: #8C9BAE;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Premium Info Box Custom Style Ala GPT Core */
    .premium-alert {
        padding: 20px;
        border-radius: 12px;
        font-size: 1.05rem;
        line-height: 1.6;
        margin-top: 15px;
        font-family: 'Segoe UI', -apple-system, sans-serif;
    }
    .premium-alert.warning {
        background: rgba(255, 74, 74, 0.06);
        border: 1px solid rgba(255, 74, 74, 0.15);
        color: #FF7373;
    }
    .premium-alert.success {
        background: rgba(0, 255, 136, 0.06);
        border: 1px solid rgba(0, 255, 136, 0.15);
        color: #63FFB4;
    }
    
    /* Smooth Scrollbar & Dynamic Padding adjustments */
    hr {
        border: 0;
        height: 1px;
        background: linear-gradient(to right, rgba(31,41,55,0), rgba(31,41,55,1), rgba(31,41,55,0));
        margin: 40px 0;
    }

    /* MELENYAPKAN TOMBOL PANAH KIRIM DI COPOK KANAN CHAT INPUT */
    button[data-testid="stChatInputSubmitButton"],
    div[data-testid="stChatInputSubmitButton"] {
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
        width: 0 !important;
        height: 0 !important;
    }
    .stChatInput button, 
    div[data-testid="stChatInput"] button {
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Main Banner Header Top Row
st.markdown('<div class="main-title">Chili Scan</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Advanced Computer Vision Platform for Real-Time Plant Diagnosis & RAG Hybrid Knowledge Hub</div>', unsafe_allow_html=True)

# =========================================================
# SYSTEM STABILIZER & SESSION STATE CONTEXTS
# =========================================================
if "diagnosis_list" not in st.session_state:
    st.session_state.diagnosis_list = []
if "konteks_penyakit" not in st.session_state:
    st.session_state.konteks_penyakit = "Belum ada analisis visual tanaman."
if "total_jelek" not in st.session_state:
    st.session_state.total_jelek = 0
if "messages" not in st.session_state:
    st.session_state.messages = []

# =========================================================
# BLOCK LEVEL 1: INTELLIGENT BATCH COMPUTER VISION SCANNER
# =========================================================
st.markdown("### 🔍 I. AI Plant Leaf Diagnosis Engine")
st.write("Unggah satu atau beberapa foto helaian daun cabai secara bersamaan. Algoritma Computer Vision akan mendeteksi area kerusakan secara instan.")

uploaded_files = st.file_uploader(
    "Seret & jatuhkan berkas citra daun cabai di bawah ini:", 
    type=["jpg", "jpeg", "png", "webp"], 
    accept_multiple_files=True,
    key="main_batch_uploader"
)

if uploaded_files:
    st.session_state.diagnosis_list = []  # Reset state lama
    temp_list = []
    
    # Loop pengolahan citra CNN
    for f in uploaded_files:
        res_p, res_pj, res_pw, res_path = prediksi_penyakit_daun(f)
        temp_list.append({
            "nama_file": f.name, "penyakit": res_p, "penjelasan": res_pj, "solusi": res_pw, "path": res_path, "raw_file": f
        })
    
    total_files = len(temp_list)
    total_sehat = sum(1 for item in temp_list if "sehat" in str(item["penyakit"]).lower() or "segar" in str(item["penyakit"]).lower())
    total_sakit = total_files - total_sehat
    st.session_state.total_jelek = total_sakit

    # Render KPI Metrics
    st.markdown(f"""
        <div class="metric-container">
            <div class="metric-card total">
                <p class="metric-val" style="color: #00F2FE;">{total_files}</p>
                <p class="metric-lbl">Total Sampel Terunggah</p>
            </div>
            <div class="metric-card sehat">
                <p class="metric-val" style="color: #00FF88;">{total_sehat}</p>
                <p class="metric-lbl">Kondisi Sehat / Prima</p>
            </div>
            <div class="metric-card sakit">
                <p class="metric-val" style="color: #FF4A4A;">{total_sakit}</p>
                <p class="metric-lbl">Terindikasi Anomali</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 📊 Hasil Analisis Visual & Rekomendasi Klinis Pakar")
    
    for idx, item in enumerate(temp_list):
        st.markdown(f"**Sampel #{idx+1} : `{item['nama_file']}`**")
        col_img, col_info = st.columns([1.1, 1.3], gap="large")
        
        diag_obj = {
            "nama_file": item["nama_file"],
            "penyakit": item["penyakit"],
            "penjelasan": item["penjelasan"],
            "solusi": item["solusi"]
        }
        st.session_state.diagnosis_list.append(diag_obj)
        
        with col_img:
            if "segar" not in str(item["penyakit"]).lower() and "sehat" not in str(item["penyakit"]).lower() and item["path"] and os.path.exists(item["path"]):
                st.image(item["path"], caption="Target Zona Kendala Fisik (Lokasi Riil)", use_container_width=True)
            else:
                img_normal = Image.open(item["raw_file"])
                st.image(img_normal, caption="Kondisi Helaian Daun Normal-Bersih", use_container_width=True)
                
        with col_info:
            if "segar" in str(item["penyakit"]).lower() or "sehat" in str(item["penyakit"]).lower():
                st.markdown("<span style='background-color:rgba(0,255,136,0.1); color:#00FF88; padding:8px 16px; border-radius:8px; font-weight:700; display:inline-block; border:1px solid rgba(0,255,136,0.25); font-size:0.95rem; margin-bottom:15px;'>🟢 KONDISI: DAUN SEGAR WALAFIAT</span>", unsafe_allow_html=True)
            else:
                st.markdown(f"<span style='background-color:rgba(255,74,74,0.1); color:#FF4A4A; padding:8px 16px; border-radius:8px; font-weight:700; display:inline-block; border:1px solid rgba(255,74,74,0.25); font-size:0.95rem; margin-bottom:15px;'>🔴 DIAGNOSA: {item['penyakit']}</span>", unsafe_allow_html=True)
            
            st.markdown(f"**🔬 Resume Patologi Jaringan:**\n{item['penjelasan']}")
            st.markdown(f"**🛠️ Instruksi Perawatan Khusus:**\n{item['solusi']}")
            
        st.markdown("<hr style='margin: 20px 0; border: 0; border-top: 1px dashed #1F2937;'/>", unsafe_allow_html=True)

    # Sinkronisasi RAG Ke Dalam Session State
    string_rag = f"Hasil deteksi laboratorium menemukan {total_sehat} sampel sehat dan {total_sakit} sampel terinfeksi penyakit. "
    string_kesimpulan_user = ""
    
    for diag in st.session_state.diagnosis_list:
        if "segar" not in str(diag["penyakit"]).lower() and "sehat" not in str(diag["penyakit"]).lower():
            string_rag += f"Sampel {diag['nama_file']} positif terkena patogen {diag['penyakit']}. "
            string_kesimpulan_user += f"Terdeteksi indikasi klinis patologi <b>{diag['penyakit']}</b> pada sampel berkas <code>{diag['nama_file']}</code>. "
            
    st.session_state.konteks_penyakit = string_rag
    
    # Render Kesimpulan Ilmiah Premium
    if st.session_state.total_jelek > 0:
        st.markdown(f"""
            <div class="premium-alert warning">
                ✨ <b>Kesimpulan Analisis Sistem:</b> {string_kesimpulan_user} Direkomendasikan melakukan isolasi atau sanitasi lahan pada area sebaran tanaman bergejala guna memutus siklus propagasi spora/virus. Gunakan AI Assistant di bawah untuk panduan kalkulasi dosis fungisida atau pestisida secara spesifik.
            </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
            <div class="premium-alert success">
                ✨ <b>Kesimpulan Analisis Sistem:</b> Evaluasi menyeluruh terhadap sampel menunjukkan indeks klorofil berada pada rentang prima. Tidak ditemukan tanda-tanda nekrosis, klorosis, maupun lesi akibat infeksi aktif patogen luar. Kondisi vegetasi dikategorikan aman dan sangat optimal.
            </div>
        """, unsafe_allow_html=True)
else:
    st.info("💡 Sistem Standby. Unggah satu atau beberapa foto daun cabai di atas untuk mengaktifkan matriks visual dashboard.")

st.markdown("---")

# =========================================================
# BLOCK LEVEL 2: CONTEXTUAL CHAT INTERACTION (AI ASSISTANT)
# =========================================================
st.markdown("")
st.write("")

# --- 1. RENDER RIWAYAT PESAN ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- 2. LOGIKA PROSES INPUT USER (TEXT-ONLY) ---
if user_query := st.chat_input("Tulis pesan atau pertanyaan agrikultur di sini...", key="chat_input"):
    
    # Tampilkan prompt teks user ke UI secara instan
    with st.chat_message("user"):
        st.markdown(user_query)

    # Amankan data pesan ke database session state history
    st.session_state.messages.append({
        "role": "user", 
        "content": user_query
    })
    
    # Trigger AI Assistant untuk menyusun respons
    with st.chat_message("assistant"):
        st.caption("Axiora AI Core Synapse is analyzing inputs...")
        
        with st.spinner("Menyusun rujukan pustaka pakar..."):
            try:
                # Transmisikan parameter teks ke modul RAG Cloud (Tanpa Image Payload)
                response = kirim_pertanyaan_ke_cloud(
                    user_query=user_query, 
                    konteks_penyakit=st.session_state.konteks_penyakit, 
                    chat_image_b64=None,
                    riwayat_chat=st.session_state.messages[:-1]
                )
                
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
                
            except Exception as e:
                # Fallback lokal jika terjadi kendala jaringan cloud luar
                st.error(f"Koneksi Cloud Terputus: {e}. Mengaktifkan basis pengetahuan lokal.")
                if st.session_state.total_jelek > 0:
                    fallback_ans = "⚠️ **Asisten Cadangan (Lokal):** Layanan cloud sedang sibuk. Berdasarkan riwayat deteksi visual di atas, disarankan untuk mengisolasi tanaman yang sakit dari tanaman sehat dan mengaplikasikan fungisida tembaga atau mankozeb dosis rendah secara berkala pada sore hari."
                else:
                    fallback_ans = "✨ **Asisten Cadangan (Lokal):** Layanan cloud sedang mengalami hambatan teknis. Apakah ada hal umum atau perawatan harian tanaman cabai yang bisa dibantu secara manual?"
                
                st.markdown(fallback_ans)
                st.session_state.messages.append({"role": "assistant", "content": fallback_ans})
                
    st.rerun()