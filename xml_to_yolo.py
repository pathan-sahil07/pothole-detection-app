import os
import xml.etree.ElementTree as ET

# Paths
images_path = "/Users/pathansahil/pothole_dataset/images"
annotations_path = "/Users/pathansahil/pothole_dataset/annotations"
labels_path = "/Users/pathansahil/pothole_dataset/labels"

os.makedirs(labels_path, exist_ok=True)

# Class name mapping
classes = ["pothole"]

for xml_file in os.listdir(annotations_path):
    if not xml_file.endswith(".xml"):
        continue

    tree = ET.parse(os.path.join(annotations_path, xml_file))
    root = tree.getroot()

    # Image size
    size = root.find("size")
    w = int(size.find("width").text)
    h = int(size.find("height").text)

    yolo_data = []

    for obj in root.findall("object"):
        cls = obj.find("name").text
        if cls not in classes:
            continue
        cls_id = classes.index(cls)

        bndbox = obj.find("bndbox")
        xmin = float(bndbox.find("xmin").text)
        ymin = float(bndbox.find("ymin").text)
        xmax = float(bndbox.find("xmax").text)
        ymax = float(bndbox.find("ymax").text)

        # Convert to YOLO format
        x_center = ((xmin + xmax) / 2) / w
        y_center = ((ymin + ymax) / 2) / h
        width = (xmax - xmin) / w
        height = (ymax - ymin) / h

        yolo_data.append(f"{cls_id} {x_center} {y_center} {width} {height}")

    # Save YOLO txt
    txt_file = os.path.join(labels_path, xml_file.replace(".xml", ".txt"))
    with open(txt_file, "w") as f:
        f.write("\n".join(yolo_data))

print("Conversion complete!")
