
import random
import shutil
from pathlib import Path

random.seed(42)

ROOT = Path(__file__).resolve().parent
IMAGE_DIR = ROOT / "images"
LABEL_DIR = ROOT / "annotationsYOLO"

images = [
    p for p in IMAGE_DIR.glob("*.png")
    if (LABEL_DIR / f"{p.stem}.txt").exists()
]

random.shuffle(images)

n = len(images)
n_train = int(n * 0.6)
n_val = int(n * 0.2)

splits = {
    "train": images[:n_train],
    "val": images[n_train:n_train + n_val],
    "test": images[n_train + n_val:]
}

for split, files in splits.items():
    image_out = IMAGE_DIR / split
    label_out = LABEL_DIR / split

    image_out.mkdir(parents=True, exist_ok=True)
    label_out.mkdir(parents=True, exist_ok=True)

    for image in files:
        label = LABEL_DIR / f"{image.stem}.txt"

        shutil.copy2(image, image_out / image.name)
        shutil.copy2(label, label_out / label.name)

    print(f"{split}: {len(files)} images")

print(f"Total: {n} images")
print("Splitting completed.")
