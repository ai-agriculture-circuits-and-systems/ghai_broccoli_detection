# ghai_broccoli_detection Dataset

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](#changelog)

Broccoli detection dataset for computer vision and deep learning research in agricultural applications. Images were collected and annotated for object detection tasks.

- Project page: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/broccoli_annotated.zip`
- Original dataset: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/broccoli_annotated.zip`

## TL;DR
- Task: detection
- Modality: RGB 
- Platform: ground/field
- Real/Synthetic: real
- Images: 500 (variable resolution, typically 1920×1080 pixels)
- Resolution: Variable (typically 1920×1080)
- Annotations: per-image CSV and JSON; COCO format available
- License: CC BY 4.0 (see LICENSE)
- Citation: see below

## Table of contents
- [Download](#download)
- [Dataset structure](#dataset-structure)
- [Sample images](#sample-images)
- [Annotation schema](#annotation-schema)
- [Stats and splits](#stats-and-splits)
- [Quick start](#quick-start)
- [Evaluation and baselines](#evaluation-and-baselines)
- [Datasheet (data card)](#datasheet-data-card)
- [Known issues and caveats](#known-issues-and-caveats)
- [License](#license)
- [Citation](#citation)
- [Changelog](#changelog)
- [Contact](#contact)

## Download
- Original dataset: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/broccoli_annotated.zip`
- This repo hosts structure and conversion scripts only; place the downloaded folders under this directory.
- Local license file: see `LICENSE` (Creative Commons Attribution 4.0 International).

## Dataset structure

This dataset follows the standardized dataset structure specification:

```
ghai_broccoli_detection/
├── broccolis/
│   ├── csv/                      # CSV annotations per image
│   ├── json/                     # Original JSON annotations
│   ├── images/                   # Images (JPG, variable resolution)
│   ├── labelmap.json            # Label mapping
│   └── sets/                     # Dataset splits
│       ├── train.txt
│       ├── val.txt
│       ├── test.txt
│       ├── all.txt
│       └── train_val.txt
├── annotations/                  # COCO format JSON (generated)
│   ├── broccolis_instances_train.json
│   ├── broccolis_instances_val.json
│   └── broccolis_instances_test.json
├── scripts/
│   ├── convert_to_coco.py       # Convert CSV to COCO format
│   └── json_to_csv.py           # Convert JSON to CSV format
├── LICENSE
├── README.md
└── requirements.txt
```

- Splits: `broccolis/sets/train.txt`, `broccolis/sets/val.txt`, `broccolis/sets/test.txt` (and also `all.txt`, `train_val.txt`) list image basenames (no extension). If missing, all images are used.

## Sample images

Below are example images from this dataset. Paths are relative to this README location.

<table>
  <tr>
    <th>Category</th>
    <th>Sample</th>
  </tr>
  <tr>
    <td><strong>Broccoli</strong></td>
    <td>
      <img src="broccolis/images/2023_03_01_08_43_38_791541_events_036c6da_oak1_rgb_10381.jpg" alt="Broccoli detection example" width="260"/>
      <div align="center"><code>broccolis/images/2023_03_01_08_43_38_791541_events_036c6da_oak1_rgb_10381.jpg</code></div>
    </td>
  </tr>
</table>

## Annotation schema
- CSV per-image schemas (stored under `broccolis/csv/` folder):
  - Columns include `item, x, y, width, height, label` (bounding boxes in absolute pixel coordinates).
  - Format: `#item,x,y,width,height,label`
- JSON per-image schemas (stored under `broccolis/json/` folder):
  - Each image has a corresponding JSON file with COCO-style format
  - Bounding boxes: `[x, y, width, height]` in absolute pixel coordinates
  - Original annotations use category_id 7 for broccoli, mapped to label_id 1 in CSV format
- COCO-style (generated):
```json
{
  "info": {"year": 2025, "version": "1.0.0", "description": "ghai_broccoli_detection broccolis train split", "url": "https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/broccoli_annotated.zip"},
  "images": [{"id": 1, "file_name": "broccolis/images/xxx.jpg", "width": 1920, "height": 1080}],
  "categories": [{"id": 1, "name": "broccoli", "supercategory": "vegetable"}],
  "annotations": [{"id": 1, "image_id": 1, "category_id": 1, "bbox": [x, y, w, h], "area": 1234, "iscrowd": 0}]
}
```

- Label maps: `broccolis/labelmap.json` defines the category mapping (background=0, broccoli=1).

## Stats and splits
- Total images: 500
- Training set: 350 images (`broccolis/sets/train.txt`)
- Validation set: 75 images (`broccolis/sets/val.txt`)
- Test set: 75 images (`broccolis/sets/test.txt`)
- Classes: 1 (broccoli)
- Splits provided via `broccolis/sets/*.txt`. You may define your own splits by editing those files.

## Quick start
Python (COCO):
```python
from pycocotools.coco import COCO
coco = COCO("annotations/broccolis_instances_train.json")
img_ids = coco.getImgIds()
img = coco.loadImgs(img_ids[0])[0]
ann_ids = coco.getAnnIds(imgIds=img['id'])
anns = coco.loadAnns(ann_ids)
```

Convert to COCO JSON:
```bash
python scripts/convert_to_coco.py --root . --out annotations --category broccolis --splits train val test
```

Dependencies:
```bash
python -m pip install pillow
```

Optional for the COCO API example:
```bash
python -m pip install pycocotools
```

## Evaluation and baselines
- Metric: mAP@[.50:.95] for detection
- Reference results: See citation paper for baseline results (if available).

## Datasheet (data card)
- Motivation: Broccoli detection in agricultural environments for computer vision and deep learning research
- Composition: High-resolution RGB images of broccoli plants in various growth stages and conditions
- Collection process: Images collected from field environments, annotated using COCO-style format
- Preprocessing: Images maintain original resolution (typically 1920×1080 pixels). Original JSON annotations converted to CSV format for compatibility.
- Distribution: Dataset available via Amazon S3
- Maintenance: Maintained by dataset contributors

## Known issues and caveats
- Original JSON annotations use category_id 7 for broccoli, which is mapped to label_id 1 in the standardized CSV format and COCO format.
- Some annotations may cover the entire image (full-image bounding boxes), which is common for classification-style annotations.
- Coordinate system: Origin at top-left corner, units in pixels.
- File naming: Images follow pattern `{timestamp}_events_{id}_{camera}_rgb_{sequence}.jpg` (e.g., `2023_03_01_08_43_38_791541_events_036c6da_oak1_rgb_10381.jpg`).
- Image resolution: Variable, typically 1920×1080 pixels.

## License
This dataset is licensed under the Creative Commons Attribution 4.0 International License (CC BY 4.0). See the `LICENSE` file for details.

Check the original dataset terms and cite appropriately.

## Citation
If you use this dataset in your research, please cite:

```bibtex
@misc{ghai2025broccoli,
  title={ghai_broccoli_detection: Broccoli Detection Dataset},
  author={GHAI},
  year={2025},
  howpublished={Amazon S3},
  url={https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/broccoli_annotated.zip}
}
```

## Changelog
- V1.0.0: Initial standardized structure and COCO conversion utility

## Contact
- Maintainers: Dataset structure maintained by the standardization team
- Original authors: GHAI
- Source: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/broccoli_annotated.zip`
