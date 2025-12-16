#!/usr/bin/env python3
"""
Convert JSON annotation files to CSV format for ghai_broccoli_detection dataset.
This script reads JSON files from broccolis/json/ and generates CSV files in broccolis/csv/.
"""

import json
import sys
from pathlib import Path


def json_to_csv(json_path: Path, csv_path: Path):
    """Convert a single JSON annotation file to CSV format."""
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Extract annotations
    annotations = data.get('annotations', [])
    categories = {cat['id']: cat['name'] for cat in data.get('categories', [])}
    
    # Map category_id to label_id (broccoli should be 1)
    # If category_id is 7, map it to 1 (broccoli)
    category_id_to_label = {7: 1}  # Map original category_id 7 to label 1
    
    with open(csv_path, 'w', encoding='utf-8', newline='') as f:
        f.write('#item,x,y,width,height,label\n')
        
        for idx, ann in enumerate(annotations):
            bbox = ann.get('bbox', [])
            if len(bbox) != 4:
                continue
            
            x, y, width, height = bbox
            category_id = ann.get('category_id', 7)
            label = category_id_to_label.get(category_id, 1)  # Default to 1 for broccoli
            
            f.write(f'{idx},{x},{y},{width},{height},{label}\n')


def main():
    """Convert all JSON files to CSV format."""
    root = Path(__file__).parent.parent
    json_dir = root / 'broccolis' / 'json'
    csv_dir = root / 'broccolis' / 'csv'
    
    csv_dir.mkdir(parents=True, exist_ok=True)
    
    json_files = sorted(json_dir.glob('*.json'))
    
    if not json_files:
        print(f"No JSON files found in {json_dir}")
        sys.exit(1)
    
    print(f"Converting {len(json_files)} JSON files to CSV format...")
    
    for json_file in json_files:
        csv_file = csv_dir / f"{json_file.stem}.csv"
        try:
            json_to_csv(json_file, csv_file)
        except Exception as e:
            print(f"Error converting {json_file}: {e}")
            continue
    
    print(f"Conversion complete. CSV files saved to {csv_dir}")


if __name__ == '__main__':
    main()

