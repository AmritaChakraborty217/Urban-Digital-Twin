# Urban Digital Twin: AI-Powered Smart City Monitoring & Disaster Prediction

A B.Tech final-year project exploring deep learning and data analytics for urban monitoring, sustainable resource management, and disaster-risk support. The implemented component in this repository is AID urban-scene image classification using EfficientNetB0 transfer learning, data augmentation, and CBAM attention.

## Team
- Amrita Chakraborty
- Siddhartha Ghosal
- Pritam Mondal
- Manoranjan Pakhira

## Repository structure
```text
Urban-Digital-Twin/
├── data/                 # Dataset instructions and source links (data not bundled)
├── models/               # Original EfficientNetB0 model checkpoint
├── notebooks/            # End-to-end Kaggle experiment notebook
├── results/              # Confirmed metrics and generated evaluation outputs
├── screenshots/          # Kaggle notebook/output evidence
├── src/                  # Utility scripts
├── requirements.txt
└── README.md
```

## Implemented experiment
- Dataset: AID scene classification (30 classes; 10,000 images in the documented split).
- Split: 8,000 training images and 2,000 validation images (80:20 stratified split).
- Backbone: EfficientNetB0 with transfer learning.
- Image size: 224 × 224.
- Augmentation: random horizontal flip, rotation, zoom, and contrast.
- Attention: CBAM (channel and spatial attention) experiment included in the notebook.

## Confirmed validation results
| Model | Validation accuracy | Validation loss |
|---|---:|---:|
| EfficientNetB0 baseline | 93.75% | 0.2075 |
| EfficientNetB0 + augmentation | 94.55% | 0.1707 |
| EfficientNetB0 + augmentation + CBAM | Not published | Not available in the recovered output |

The CBAM experiment is included in the notebook, but its final comparable metrics and trained `.keras` checkpoint were not available in the recovered files. Run the notebook to regenerate them. Do not interpret the baseline checkpoint in `models/` as an augmentation or CBAM model.

## Run in Kaggle (recommended)
1. Open `notebooks/Urban_Digital_Twin_AID_Augmentation_CBAM.ipynb` in Kaggle.
2. Add the AID dataset: [AID on Kaggle](https://www.kaggle.com/datasets/jiayuanchengala/aid-scene-classification-datasets).
3. Add the original trained model as a Kaggle input, or update `MODEL_PATH` in the notebook to the correct path. The repository checkpoint is `models/best_aid_model.keras`.
4. Run the notebook cells in order.
5. The notebook saves augmentation/CBAM model files, training histories, classification reports, confusion matrices, and comparison plots under its Kaggle working output directory. Download those generated files after a successful run.

## Local utilities
Install dependencies:
```bash
pip install -r requirements.txt
```
Inspect AID class folders:
```bash
python src/inspect_aid_dataset.py /path/to/AID
```
Evaluate a saved model:
```bash
python src/evaluate_saved_model.py --data /path/to/AID --model models/best_aid_model.keras
```

## Datasets
Dataset links and setup notes are in [`data/README.md`](data/README.md). Dataset files are not redistributed in this repository.

## Current scope and future work
The current completed implementation focuses on the AID image-classification experiment. Renewable-energy analysis, electricity-consumption analysis, integrated urban dashboard/digital-twin functionality, and end-to-end disaster prediction are planned extensions and should not be described as completed until implemented and evaluated.

## Evidence
Kaggle notebook and output screenshots are in [`screenshots/`](screenshots/). The screenshot showing the Kaggle Output tab documents the output-download interface; it does not imply that model artifacts were successfully downloaded.
