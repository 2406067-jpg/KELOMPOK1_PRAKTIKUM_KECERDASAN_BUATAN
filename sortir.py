import os
import shutil
from pathlib import Path

# Skrip ini menggunakan path relatif dari lokasi file ini dijalankan.
# Pastikan struktur folder Anda adalah:
# Project_AI_Kelompok1/
#  ├── sortir.py
#  ├── Chili-Leaf-Disease-Dataset-main/  (Folder dataset mentah)
#  └── data/dataset/                     (Folder tujuan)

BASE_DIR = Path(__file__).resolve().parent
folder_asal = BASE_DIR / "Chili-Leaf-Disease-Dataset-main"
folder_target_segar = BASE_DIR / "data" / "dataset" / "daun_segar"
folder_target_jelek = BASE_DIR / "data" / "dataset" / "daun_jelek"

# Bikin folder target otomatis kalau belum ada
folder_target_segar.mkdir(parents=True, exist_ok=True)
folder_target_jelek.mkdir(parents=True, exist_ok=True)

print("🚀 Memulai proses sortir dataset ke dalam dua kelas...")

total_segar = 0
total_jelek = 0

# Proses scan dan pemindahan otomatis
for root, _, files in os.walk(folder_asal):
    for file in files:
        if file.lower().endswith(('.png', '.jpg', '.jpeg')):
            jalur_asal = Path(root) / file
            
            # Kalau berasal dari folder Healthy Leaf, masuk ke daun_segar
            if "healthy leaf" in root.lower():
                shutil.move(str(jalur_asal), folder_target_segar / file)
                total_segar += 1
            else:
                # Sisanya (Leaf Curl, Spot, Whitefly, Yellowish) masuk ke daun_jelek
                shutil.move(str(jalur_asal), folder_target_jelek / file)
                total_jelek += 1

print("\n🎉 Proses sortir dataset telah selesai.")
print(f"✅ Berhasil memindahkan {total_segar} file ke -> {folder_target_segar.relative_to(BASE_DIR)}")
print(f"✅ Berhasil memindahkan {total_jelek} file ke -> {folder_target_jelek.relative_to(BASE_DIR)}")