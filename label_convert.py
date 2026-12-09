
import xml.etree.ElementTree as ET
from pathlib import Path

XML_DIR = Path("annotations")
LABEL_DIR = Path("labels")

CLASS_MAP = {
    "without_mask": 0,
    "with_mask": 1,
}

LABEL_DIR.mkdir(parents=True, exist_ok=True)

for xml_file in XML_DIR.glob("*.xml"):
    root = ET.parse(xml_file).getroot()

    width = int(root.find("size/width").text)
    height = int(root.find("size/height").text)

    labels = []

    for obj in root.findall("object"):
        name = obj.find("name").text

        if name not in CLASS_MAP:
            continue

        box = obj.find("bndbox")

        xmin = float(box.find("xmin").text)
        ymin = float(box.find("ymin").text)
        xmax = float(box.find("xmax").text)
        ymax = float(box.find("ymax").text)

        x_center = ((xmin + xmax) / 2) / width
        y_center = ((ymin + ymax) / 2) / height
        box_width = (xmax - xmin) / width
        box_height = (ymax - ymin) / height

        labels.append(
            f"{CLASS_MAP[name]} "
            f"{x_center:.6f} {y_center:.6f} "
            f"{box_width:.6f} {box_height:.6f}"
        )

    output_file = LABEL_DIR / f"{xml_file.stem}.txt"
    output_file.write_text("\n".join(labels))

print("Conversion completed.")
