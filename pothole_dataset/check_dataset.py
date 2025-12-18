import os

# Paths
dataset_path = "/Users/pathansahil/pothole_dataset"
images_path = os.path.join(dataset_path, "images")
labels_path = os.path.join(dataset_path, "labels")

def check_dataset():
    print("🔍 Checking dataset...\n")

    problems = []
    total_images = 0
    total_labels = 0

    for split in ["train", "val"]:
        img_dir = os.path.join(images_path, split)
        lbl_dir = os.path.join(labels_path, split)

        img_files = [f for f in os.listdir(img_dir) if f.lower().endswith(('.jpg', '.png', '.jpeg'))]
        lbl_files = [f for f in os.listdir(lbl_dir) if f.endswith(".txt")]

        total_images += len(img_files)
        total_labels += len(lbl_files)

        # Check for missing labels
        for img in img_files:
            base = os.path.splitext(img)[0]
            if f"{base}.txt" not in lbl_files:
                problems.append(f"❌ Missing label for {split}/images/{img}")

        # Check for extra labels
        for lbl in lbl_files:
            base = os.path.splitext(lbl)[0]
            if f"{base}.jpg" not in img_files and f"{base}.png" not in img_files:
                problems.append(f"⚠️ Extra label {split}/labels/{lbl} (no matching image)")

    # Summary
    print(f"✅ Total images: {total_images}")
    print(f"✅ Total labels: {total_labels}")
    print(f"⚠️ Problems found: {len(problems)}\n")

    if problems:
        for p in problems[:20]:  # print first 20 only
            print(p)
        if len(problems) > 20:
            print(f"... and {len(problems)-20} more")

    else:
        print("🎉 Dataset looks clean!")

if __name__ == "__main__":
    check_dataset()
