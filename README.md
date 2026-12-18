# Urban Digital Twin — AID Augmentation and CBAM Experiment

This repository contains the AID scene-classification experiment for the project
**Urban Digital Twin: AI-Powered Smart City Monitoring & Disaster Prediction**.

## Experiment scope

- Dataset: AID scene classification dataset (30 scene classes).
- Input size: 224 × 224 RGB images.
- Train/validation split: stratified 80:20 split (8,000 training and 2,000 validation images when using the full 10,000-image AID dataset).
- Backbone: EfficientNetB0.
- Experiments: data augmentation and data augmentation + CBAM attention.
- Metrics: validation accuracy/loss, classification report, confusion matrix, and learning curves.

## Notebook

Open `Urban_Digital_Twin_AID_Augmentation_CBAM.ipynb`.

## Kaggle inputs required

The notebook expects these datasets to be attached as Kaggle inputs:

1. AID dataset: `jiayuanchengala/aid-scene-classification-datasets`
2. Original trained model dataset: `amritachakraborty217/urban-ai-trained-model`

The notebook uses Kaggle input paths. If you run it outside Kaggle, update the paths accordingly.

## Results

The notebook generates model files, training-history CSV files, classification reports,
confusion matrices, and accuracy/loss comparison plots under:

`/kaggle/working/augmentation_results/`

Use the metrics from the latest completed run in the final report. Earlier experiment
metrics should not be mixed with results from a different data split or run.

## Project status

This repository section documents the AID image-classification experiment only.
The renewable-energy model, electricity-consumption model, and integrated smart-city
dashboard should be added when those components are completed.

## Dataset

The AID dataset is not included in this repository. Obtain it from its Kaggle source:
https://www.kaggle.com/datasets/jiayuanchengala/aid-scene-classification-datasets
