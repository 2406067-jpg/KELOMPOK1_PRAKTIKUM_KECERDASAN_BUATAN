#!/bin/bash

# =========================================================================
# AXIORA AI - AUTOMATED CNN BRAIN RETRAINING BASH SCRIPT (KELOMPOK 1)
# =========================================================================

# Menghentikan eksekusi script jika terjadi error di tengah jalan
set -e

echo "======================================================="
# Teks gaya konsol premium untuk presentasi
echo "     AXIORA AI CORE PIPELINE: TRAINING RUNNER"
echo "======================================================="
echo "[1/3] Memeriksa struktur folder dataset..."

# Validasi apakah folder dataset dan sub-foldernya ada
if [ -d "dataset/daun_segar" ]; then
    echo "--> [OK] Folder dataset Kelompok 1 terdeteksi lengkap."
else
    echo "--> [ERROR] Struktur dataset tidak ditemukan!"
    echo "Pastikan folder dataset diletakkan di root dengan susunan:"
    echo "dataset/daun_berkutu, dataset/daun_jamur, dll."
    exit 1
fi

echo "[2/3] Memperbarui/memverifikasi dependensi modul Tensorflow..."
# Memastikan library pendukung dasar siap dieksekusi
pip install --upgrade pip
pip install tensorflow numpy pillow opencv-python

echo "[3/3] Meluncurkan runtime kompilasi komputasi Python..."
echo "-------------------------------------------------------"

# Menjalankan core training python script
python train.py

echo "-------------------------------------------------------"
echo "[FINISH] Pipeline pembaruan kecerdasan buatan sukses!"
echo "Model 'model_cabai.h5' sekarang siap digunakan di dashboard utama."
echo "======================================================="