# train.py
import os
import sys
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# Target kelas wajib Kelompok 1
TARGET_CLASSES = ["daun_berkutu", "daun_jamur", "daun_keriting", "daun_kuning", "daun_segar"]

print("=======================================================")
print("    AXIORA AI AUTOMATIC DATASET PATH FINDER ENGINE")
print("=======================================================")

# --- TRACKING ENGINE: Mencari folder 'daun_segar' secara rekursif ---
root_project = os.getcwd()
found_dataset_dir = None

print(f"[INFO] Scanning direktori: {root_project} ...")
for root, dirs, files in os.walk(root_project):
    # Jika dalam folder tersebut ada subfolder 'daun_segar' dan 'daun_kuning', kunci path-nya!
    if "daun_segar" in dirs and "daun_kuning" in dirs:
        found_dataset_dir = root
        break

if found_dataset_dir is None:
    print("\n[❌ ERROR ABSOLUT] Sistem gagal total menemukan folder kelas lu!")
    print("Tolong pastikan folder-folder berikut ada di dalam project lu:")
    print("-> daun_berkutu, daun_jamur, daun_keriting, daun_kuning, daun_segar")
    print("\nIsi folder saat ini yang terdeteksi oleh Python:")
    print(os.listdir(root_project))
    sys.exit(1)

print(f"[🟢 SUCCESS] Folder dataset ditemukan di: '{os.path.abspath(found_dataset_dir)}'\n")

MODEL_OUTPUT = "model_cabai.h5"

# 1. Image Data Generator dengan Augmentasi Gambar
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=25,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest',
    validation_split=0.2
)

# Load data menggunakan path otomatis yang berhasil ditemukan oleh tracking engine
train_generator = train_datagen.flow_from_directory(
    found_dataset_dir,
    target_size=(150, 150),
    batch_size=32,
    class_mode='categorical',
    classes=TARGET_CLASSES,
    subset='training'
)

validation_generator = train_datagen.flow_from_directory(
    found_dataset_dir,
    target_size=(150, 150),
    batch_size=32,
    class_mode='categorical',
    classes=TARGET_CLASSES,
    subset='validation'
)

print("\n--> Urutan indeks kelas final:")
print(train_generator.class_indices)

# 2. Arsitektur CNN Masterclass Kelompok 1 (Output Layer: 5 Unit Dense Softmax)
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(150, 150, 3)),
    MaxPooling2D(2, 2),
    
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(2, 2),
    
    Conv2D(128, (3, 3), activation='relu'),
    MaxPooling2D(2, 2),
    
    Flatten(),
    Dense(512, activation='relu'),
    Dropout(0.5),
    Dense(5, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

# 3. Proses Training Eksekusi
print("\n[INFO] Memulai Proses Training Otak CNN Axiora AI...")
model.fit(
    train_generator,
    epochs=20,
    validation_data=validation_generator,
    verbose=1
)

# 4. Save Model Overwrite
model.save(MODEL_OUTPUT)
print(f"\n[SUCCESS] Otak baru berhasil dilatih dan disimpan ke file: '{MODEL_OUTPUT}'")