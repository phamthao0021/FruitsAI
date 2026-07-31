import os
import random
import shutil

random.seed(42)

DATASET = "dataset"

train_dir = os.path.join(DATASET, "train")
val_dir = os.path.join(DATASET, "val")
test_dir = os.path.join(DATASET, "test")

classes = os.listdir(train_dir)

for cls in classes:

    src_folder = os.path.join(train_dir, cls)

    if not os.path.isdir(src_folder):
        continue

    os.makedirs(os.path.join(val_dir, cls), exist_ok=True)
    os.makedirs(os.path.join(test_dir, cls), exist_ok=True)

    images = [
        f for f in os.listdir(src_folder)
        if f.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

    random.shuffle(images)

    total = len(images)

    val_num = int(total * 0.1)
    test_num = int(total * 0.1)

    val_images = images[:val_num]
    test_images = images[val_num:val_num + test_num]

    for img in val_images:
        shutil.move(
            os.path.join(src_folder, img),
            os.path.join(val_dir, cls, img)
        )

    for img in test_images:
        shutil.move(
            os.path.join(src_folder, img),
            os.path.join(test_dir, cls, img)
        )

    print(f"{cls}:")
    print(f" Train: {len(os.listdir(src_folder))}")
    print(f" Val:   {len(val_images)}")
    print(f" Test:  {len(test_images)}")

print("Done!")