import os
import cv2
import random
import shutil
from pathlib import Path

# ==== CONFIG ====
INPUT_DIR = r'C:\Users\eshaa\Downloads\garbage_classification'       # Original dataset folder
OUTPUT_DIR = r"C:\Users\eshaa\AppData\Local\Programs\Python\datasets\trashnew\plswork"     # Output directory
SPLIT_RATIOS = (0.7, 0.15, 0.15)  # Train, Val, Test
IMAGE_EXTS = ['.jpg', '.jpeg', '.png']
random.seed(42)

# ==== Create class mapping ====
class_names = sorted([d for d in os.listdir(INPUT_DIR) if os.path.isdir(os.path.join(INPUT_DIR, d))])
class_to_id = {name: idx for idx, name in enumerate(class_names)}
print("Class mapping:", class_to_id)

# ==== Create output structure ====
for split in ['train', 'val', 'test']:
    os.makedirs(os.path.join(OUTPUT_DIR, 'images', split), exist_ok=True)
    os.makedirs(os.path.join(OUTPUT_DIR, 'labels', split), exist_ok=True)

# ==== Process Each Class ====
for class_name in class_names:
    class_dir = os.path.join(INPUT_DIR, class_name)
    img_files = [f for f in os.listdir(class_dir) if Path(f).suffix.lower() in IMAGE_EXTS]
    random.shuffle(img_files)

    total = len(img_files)
    train_end = int(total * SPLIT_RATIOS[0])
    val_end = train_end + int(total * SPLIT_RATIOS[1])

    splits = {
        'train': img_files[:train_end],
        'val': img_files[train_end:val_end],
        'test': img_files[val_end:]
    }

    for split, files in splits.items():
        for img_file in files:
            class_id = class_to_id[class_name]
            img_path = os.path.join(class_dir, img_file)
            img = cv2.imread(img_path)

            if img is None:
                print(f"Skipping unreadable image: {img_path}")
                continue

            h, w = img.shape[:2]
            x_center, y_center = 0.5, 0.5
            width, height = 1.0, 1.0

            label = f"{class_id} {x_center} {y_center} {width} {height}\n"
            base_name = f"{class_name}_{Path(img_file).stem}"

            out_img_path = os.path.join(OUTPUT_DIR, 'images', split, base_name + '.jpg')
            out_label_path = os.path.join(OUTPUT_DIR, 'labels', split, base_name + '.txt')

            cv2.imwrite(out_img_path, img)
            with open(out_label_path, 'w') as f:
                f.write(label)

print("✅ Dataset with 70/15/15 split prepared successfully.")
