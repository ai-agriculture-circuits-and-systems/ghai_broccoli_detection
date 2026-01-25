# ghai_broccoli_detection Dataset

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-green?logo=creativecommons&logoColor=white)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/version-1.0.0-blue?logo=semver&logoColor=white)](https://github.com/your-repo/ghai_broccoli_detection)
[![GitHub stars](https://img.shields.io/github/stars/your-repo/ghai_broccoli_detection?style=flat&logo=github&label=Stars&color=orange&labelColor=orange&logoColor=white)](https://github.com/your-repo/ghai_broccoli_detection)
[![GitHub forks](https://img.shields.io/github/forks/your-repo/ghai_broccoli_detection?style=flat&logo=github&label=Forks&color=yellow&labelColor=yellow&logoColor=white)](https://github.com/your-repo/ghai_broccoli_detection)
[![GitHub watchers](https://img.shields.io/github/watchers/your-repo/ghai_broccoli_detection?style=flat&logo=github&label=Watchers&color=cyan&labelColor=cyan&logoColor=white)](https://github.com/your-repo/ghai_broccoli_detection)
[![GitHub issues](https://img.shields.io/github/issues/your-repo/ghai_broccoli_detection?style=flat&logo=github&label=Issues&color=red&labelColor=red&logoColor=white)](https://github.com/your-repo/ghai_broccoli_detection/issues)
[![GitHub pull requests](https://img.shields.io/github/issues-pr/your-repo/ghai_broccoli_detection?style=flat&logo=github&label=PRs&color=lime&labelColor=lime&logoColor=white)](https://github.com/your-repo/ghai_broccoli_detection/pulls)
[![GitHub contributors](https://img.shields.io/github/contributors/your-repo/ghai_broccoli_detection?style=flat&logo=github&label=Contributors&color=purple&labelColor=purple&logoColor=white)](https://github.com/your-repo/ghai_broccoli_detection/graphs/contributors)
[![GitHub last commit](https://img.shields.io/github/last-commit/your-repo/ghai_broccoli_detection?style=flat&logo=github&label=Last%20Commit&color=gray&labelColor=gray&logoColor=white)](https://github.com/your-repo/ghai_broccoli_detection/commits)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.xxxxx-indigo?logo=doi&logoColor=white)](https://doi.org/10.5281/zenodo.xxxxx)

Broccoli detection dataset for computer vision and deep learning research in agricultural applications. Images were collected and annotated for object detection tasks.

- **Project page**: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/broccoli_annotated.zip`
- **Dataset repository**: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/broccoli_annotated.zip`

## TL;DR

- **Task**: Object detection
- **Modality**: RGB
- **Platform**: Ground/field
- **Real/Synthetic**: Real
- **Images**: 500 labeled images
- **Classes**: 1 (broccoli)
- **Resolution**: Variable (typically 1920×1080 pixels)
- **Annotations**: Per-image CSV and JSON; COCO format available
- **License**: CC BY 4.0 (see LICENSE)
- **Citation**: See below

## Table of Contents
- [Download](#download)
- [Dataset Structure](#dataset-structure)
- [Sample Images](#sample-images)
- [Annotation Schema](#annotation-schema)
- [Stats and Splits](#stats-and-splits)
- [Quick Start](#quick-start)
- [Evaluation and Baselines](#evaluation-and-baselines)
- [Datasheet (Data Card)](#datasheet-data-card)
- [Known Issues and Caveats](#known-issues-and-caveats)
- [License](#license)
- [Citation](#citation)
- [Changelog](#changelog)
- [Contact](#contact)

## Download

- **Original dataset**: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/broccoli_annotated.zip`
- **This repository**: Hosts structure and conversion scripts only; place the downloaded folders under this directory.
- **Local license file**: See `LICENSE` (CC BY 4.0).

## Dataset Structure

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

## Sample Images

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

## Annotation Schema

- **CSV per-image schemas** (stored under `broccolis/csv/` folder):
  - Columns include `item, x, y, width, height, label` (bounding boxes in absolute pixel coordinates).
  - Format: `#item,x,y,width,height,label`
  
- **JSON per-image schemas** (stored under `broccolis/json/` folder):
  - Each image has a corresponding JSON file with COCO-style format
  - Bounding boxes: `[x, y, width, height]` in absolute pixel coordinates
  - Original annotations use category_id 7 for broccoli, mapped to label_id 1 in CSV format
  
- **COCO-style** (generated):
```json
{
  "info": {"year": 2025, "version": "1.0.0", "description": "ghai_broccoli_detection broccolis train split", "url": "https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/broccoli_annotated.zip"},
  "images": [{"id": 1, "file_name": "broccolis/images/xxx.jpg", "width": 1920, "height": 1080}],
  "categories": [{"id": 1, "name": "broccoli", "supercategory": "vegetable"}],
  "annotations": [{"id": 1, "image_id": 1, "category_id": 1, "bbox": [x, y, w, h], "area": 1234, "iscrowd": 0}]
}
```

- **Label maps**: `broccolis/labelmap.json` defines the category mapping (background=0, broccoli=1).

## Stats and Splits
- Total images: 500
- Training set: 350 images (`broccolis/sets/train.txt`)
- Validation set: 75 images (`broccolis/sets/val.txt`)
- Test set: 75 images (`broccolis/sets/test.txt`)
- Classes: 1 (broccoli)
- Splits provided via `broccolis/sets/*.txt`. You may define your own splits by editing those files.

## Quick Start

### Using COCO API

```python
from pycocotools.coco import COCO
import json

# Load COCO annotations
coco = COCO('annotations/broccolis_instances_train.json')

# Get all image IDs
img_ids = coco.getImgIds()

# Get annotations for first image
ann_ids = coco.getAnnIds(imgIds=img_ids[0])
anns = coco.loadAnns(ann_ids)

# Load image info
img_info = coco.loadImgs(img_ids[0])[0]
print(f"Image: {img_info['file_name']}")
print(f"Size: {img_info['width']}x{img_info['height']}")
```

### Converting to COCO format

If you need to regenerate COCO annotations from CSV files:

```bash
python scripts/convert_to_coco.py --root . --out annotations \
    --category broccolis --splits train val test
```

### Dependencies

**Required**:
- `Pillow>=9.5` (for image processing)

**Optional**:
- `pycocotools>=2.0.7` (for COCO API)

Install with:
```bash
pip install -r requirements.txt
```

## Evaluation and Baselines

- **Primary metric**: mAP@[.50:.95] for detection
- **Baseline results**: See citation paper for baseline results (if available).

## Datasheet (Data Card)

### Motivation

This dataset was created to support research in broccoli detection in agricultural environments for computer vision and deep learning research, which is crucial for automated crop monitoring and yield estimation.

### Composition

The dataset consists of:
- **Image types**: High-resolution RGB images of broccoli plants in various growth stages and conditions
- **Categories**: 1 class (broccoli)
- **Annotation format**: Bounding boxes for object detection

### Collection Process

- **Source**: Images collected from field environments
- **Annotation tool**: Annotated using COCO-style format
- **Validation**: Manual validation of images and annotations

### Preprocessing

- Images maintain original resolution (typically 1920×1080 pixels)
- Original JSON annotations converted to CSV format for compatibility
- COCO format annotations generated from CSV files

### Distribution

- Dataset is distributed under CC BY 4.0 license
- Dataset available via Amazon S3
- This repository provides standardized structure and conversion scripts

### Maintenance

- Dataset structure has been standardized according to the dataset structure specification
- COCO format annotations are generated from CSV files using the provided conversion script

## Known Issues and Caveats
- Original JSON annotations use category_id 7 for broccoli, which is mapped to label_id 1 in the standardized CSV format and COCO format.
- Some annotations may cover the entire image (full-image bounding boxes), which is common for classification-style annotations.
- Coordinate system: Origin at top-left corner, units in pixels.
- File naming: Images follow pattern `{timestamp}_events_{id}_{camera}_rgb_{sequence}.jpg` (e.g., `2023_03_01_08_43_38_791541_events_036c6da_oak1_rgb_10381.jpg`).
- Image resolution: Variable, typically 1920×1080 pixels.

## License

This dataset is licensed under the Creative Commons Attribution 4.0 International License (CC BY 4.0).

Check the original dataset terms and cite appropriately.

See `LICENSE` file for full license text.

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

- **V1.0.0** (2025): Initial standardized structure and COCO conversion utility

## Contact

- **Maintainers**: Dataset structure maintained by the standardization team
- **Original authors**: GHAI
- **Source**: `https://ghaipublic.s3.us-west-2.amazonaws.com/datasets/broccoli_annotated.zip`
