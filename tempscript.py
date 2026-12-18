import os
import random
import shutil

# Set seed for reproducibility
random.seed(42)

# Paths
image_dir = r'C:\Users\eshaa\Downloads\images'
label_dir = r'C:\Users\eshaa\Downloads\labels'
output_dir = r'C:\Users\eshaa\AppData\Local\Programs\Python\datasets\trashnewest'

# Create output subfolders
splits = ['train', 'val', 'test']
for split in splits:
    os.makedirs(os.path.join(output_dir, 'images', split), exist_ok=True)
    os.makedirs(os.path.join(output_dir, 'labels', split), exist_ok=True)

# Get all image files (you can add more extensions if needed)
image_extensions = ['.jpg', '.jpeg', '.png']
image_files = [f for f in os.listdir(image_dir) if os.path.splitext(f)[1].lower() in image_extensions]

# Shuffle the dataset
random.shuffle(image_files)

# Split sizes
total = len(image_files)
train_split = int(0.7 * total)
val_split = int(0.15 * total)

train_files = image_files[:train_split]
val_files = image_files[train_split:train_split + val_split]
test_files = image_files[train_split + val_split:]

# Helper to copy image and matching label
def copy_pair(file_list, split):
    for img_file in file_list:
        label_file = os.path.splitext(img_file)[0] + '.txt'

        # Source paths
        img_src = os.path.join(image_dir, img_file)
        label_src = os.path.join(label_dir, label_file)

        # Dest paths
        img_dst = os.path.join(output_dir, 'images', split, img_file)
        label_dst = os.path.join(output_dir, 'labels', split, label_file)

        # Copy files
        shutil.copy2(img_src, img_dst)
        if os.path.exists(label_src):  # only copy label if it exists
            shutil.copy2(label_src, label_dst)

# Copy all files to appropriate split
copy_pair(train_files, 'train')
copy_pair(val_files, 'val')
copy_pair(test_files, 'test')

print(f"Dataset split complete! Total images: {total}")
print(f"Train: {len(train_files)}, Val: {len(val_files)}, Test: {len(test_files)}")
