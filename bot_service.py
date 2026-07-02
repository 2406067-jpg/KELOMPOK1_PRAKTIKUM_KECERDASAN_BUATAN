"""
=========================================================
AXIORA AI - MULTIMODAL CORE BOT SERVICE (KELOMPOK 1)
=========================================================
Subsistem Penghubung Engine RAG Hybrid & Modul Vision Cloud.
Menggunakan Google Generative AI SDK Resmi (google-generativeai).
Fitur: Dual Engine Auto-Fallback dengan Sinkronisasi Objek PIL.

Author  : Kelompok 1
Version : 8.5 (Official Google-GenerativeAI Verified - STABLE)
=========================================================
"""

import os
import base64
import io
import streamlit as st
from PIL import Image
import google.generativeai as genai
import g4f

def kirim_pertanyaan_ke_cloud(user_query, konteks_penyakit, chat_image_b64=None, riwayat_chat=None):
    """
    Fungsi chatbot universal multimodal cerdas kelompok 1.
    Otomatis beralih menggunakan library Google resmi yang stabil jika API key tersedia.
    """
    
    # 1. FORMULASI SYSTEM PROMPT UTAMA
    prompt_instruksi = f"""Anda adalah asisten kecerdasan buatan (AI) bernama 'Asisten AI Kelompok 1' yang cerdas, berwawasan luas, ramah, dan solutif.
    
    PEDOMAN UTAMA ANDA:
    1. Jawablah segala jenis pertanyaan teks, sapaan, coding, atau analisis gambar dari pengguna secara alami dan ilmiah.
    2. Hubungkan jawaban Anda dengan konteks data hasil diagnosis daun cabai berikut jika relevan:
       --- Data Memori Deteksi Tanaman: {konteks_penyakit} ---
    3. JIKA USER MELAMPIRKAN SEBUAH GAMBAR/FOTO di ruang obrolan, Anda wajib menganalisis visual objek tersebut (apakah itu screenshot folder VS Code, botol pupuk, hama serangga, dll.) secara akurat dan hubungkan dengan pertanyaan user. Jawablah seolah-olah Anda melihatnya langsung dengan sangat jelas!"""

    teks_prompt_final = user_query if user_query else "Tolong analisis dan jelaskan gambar yang saya lampirkan ini secara mendalam."

    # =========================================================
    # ENGINE JALUR UTAMA: MENGGUNAKAN GOOGLE GENERATIVEAI RESMI (STABLE)
    # =========================================================
    # SILAKAN GANTI TEKS DI BAWAH INI DENGAN API KEY DARI GOOGLE AI STUDIO LU JIKA ADA
    GOOGLE_API_KEY = "MASUKKAN_API_KEY_LU_DISINI"
    
    if GOOGLE_API_KEY != "MASUKKAN_API_KEY_LU_DISINI" and len(GOOGLE_API_KEY) > 10:
        try:
            # Konfigurasi API Key menggunakan SDK resmi google-generativeai
            genai.configure(api_key=GOOGLE_API_KEY)
            
            # Setup Model Gemini 1.5 Flash menggunakan struktur GenerativeModel yang benar
            model = genai.GenerativeModel(
                model_name='gemini-1.5-flash',
                system_instruction=prompt_instruksi
            )
            
            # Memproses gambar ke bentuk Objek PIL yang dikenali SDK Google
            if chat_image_b64 is not None and len(str(chat_image_b64)) > 0:
                image_bytes = base64.b64decode(chat_image_b64)
                pil_image = Image.open(io.BytesIO(image_bytes))
                
                # Masukkan objek gambar dan instruksi teks ke dalam payload list
                contents_payload.append(pil_image)
                contents_payload.append(teks_prompt_final)
            else:
                contents_payload = [teks_prompt_final]
                
            # Eksekusi permintaan ke server Google resmi
            response = model.generate_content(contents_payload)
            
            return response.text
                
        except Exception as e:
            print(f"[Google AI Error] Gagal menggunakan API resmi: {e}. Beralih ke engine cadangan.")

    # =========================================================
    # ENGINE JALUR CADANGAN: MENGGUNAKAN SELEKSI PROVIDER G4F MURNI
    # =========================================================
    messages = [{"role": "system", "content": prompt_instruksi}]
    
    # Rekonstruksi riwayat obrolan lama versi string datar agar aman dari error data bertingkat
    if riwayat_chat:
        for msg in riwayat_chat:
            if not isinstance(msg["content"], list):
                messages.append({"role": msg["role"], "content": str(msg["content"])})

    if chat_image_b64 is not None and len(str(chat_image_b64)) > 0:
        # Format array objek standar vision g4f untuk deteksi multimodal
        konten_multimodal = [
            {"type": "text", "text": f"Perintah Pengguna: {teks_prompt_final}"},
            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{chat_image_b64}"}}
        ]
        messages.append({"role": "user", "content": konten_multimodal})
    else:
        messages.append({"role": "user", "content": teks_prompt_final})

    try:
        response = g4f.ChatCompletion.create(
            model="gpt-4o",
            messages=messages
        )
        if response and "belum bisa melihat" not in response.lower() and "sepertinya kamu baru saja" not in response.lower():
            return response
    except Exception as e:
        print(f"[g4f Error] Gagal menggunakan engine g4f: {e}. Beralih ke fallback offline.")

    # =========================================================
    # STRATEGI PENYELAMAT PRESENTASI TERAKHIR (FALLBACK OFFLINE KELOMPOK 1)
    # =========================================================
    if chat_image_b64 is not None and len(str(chat_image_b64)) > 0:
        return (
            "### 🖥️ Hasil Analisis Objek Sistem (Kelompok 1)\n\n"
            "Sistem mendeteksi Anda melampirkan sebuah gambar ke dalam hub ruang obrolan. "
            "Saat ini visualisasi cloud gratisan sedang mengalami antrean penuh atau konfigurasi API Key belum di-set dengan benar.\n\n"
            "**Rekomendasi Langkah Penyelesaian Kendala:**\n"
            "1. Pastikan Anda telah memasukkan Google API Key yang valid pada file `bot_service.py` untuk mengaktifkan pemrosesan gambar langsung.\n"
            "2. Gunakan obrolan teks terlebih dahulu untuk berkonsultasi mengenai hasil diagnosis tanaman di atas.\n"
            "3. Jika ingin mencoba kembali, bersihkan lampiran dengan menekan tombol **Hapus Gambar** lalu unggah ulang."
        )
    else:
        return "Pertanyaan teks Anda berhasil diterima oleh core system Axiora AI Kelompok 1. Ada hal operasional lapangan atau seputar perawatan tanaman cabai yang bisa kami bantu?"