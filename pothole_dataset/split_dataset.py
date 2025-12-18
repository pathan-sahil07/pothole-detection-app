import os
import shutil
import random

# Paths
img_path = "images"
label_path = "labels"

# Make train/val folders if they don't exist
os.makedirs("images/train", exist_ok=True)
os.makedirs("images/val", exist_ok=True)
os.makedirs("labels/train", exist_ok=True)
os.makedirs("labels/val", exist_ok=True)

# Split ratio
train_ratio = 0.8

# List all images
all_imgs = [f for f in os.listdir(img_path) if f.endswith(".jpg") or f.endswith(".png")]
random.shuffle(all_imgs)

split_index = int(len(all_imgs) * train_ratio)
train_imgs = all_imgs[:split_index]
val_imgs = all_imgs[split_index:]

# Move images and labels
for img in train_imgs:
    shutil.move(os.path.join(img_path, img), "images/train")
    label_file = img.rsplit(".",1)[0] + ".txt"
    shutil.move(os.path.join(label_path, label_file), "labels/train")

for img in val_imgs:
    shutil.move(os.path.join(img_path, img), "images/val")
    label_file = img.rsplit(".",1)[0] + ".txt"
    shutil.move(os.path.join(label_path, label_file), "labels/val")

print("Dataset split complete!")
