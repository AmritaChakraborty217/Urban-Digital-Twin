"""Evaluate a saved Keras image classifier on a folder-per-class dataset.

Example:
python src/evaluate_saved_model.py --data data/AID --model models/best_aid_model.keras
"""
import argparse
from pathlib import Path
import tensorflow as tf
from sklearn.metrics import classification_report, confusion_matrix
import numpy as np
import pandas as pd

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--data', required=True, help='Dataset directory with one subfolder per class')
    p.add_argument('--model', required=True, help='Path to .keras model')
    p.add_argument('--image-size', type=int, default=224)
    p.add_argument('--batch-size', type=int, default=32)
    p.add_argument('--output-dir', default='results/evaluation')
    a = p.parse_args()
    data_dir, model_path = Path(a.data), Path(a.model)
    if not data_dir.is_dir(): raise SystemExit(f'Dataset not found: {data_dir}')
    if not model_path.is_file(): raise SystemExit(f'Model not found: {model_path}')
    ds = tf.keras.utils.image_dataset_from_directory(
        data_dir, image_size=(a.image_size, a.image_size), batch_size=a.batch_size,
        shuffle=False, label_mode='int')
    class_names = ds.class_names
    model = tf.keras.models.load_model(model_path, compile=False)
    model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    loss, accuracy = model.evaluate(ds, verbose=1)
    y_true = np.concatenate([y.numpy() for _, y in ds])
    probs = model.predict(ds, verbose=1)
    y_pred = probs.argmax(axis=1)
    out = Path(a.output_dir); out.mkdir(parents=True, exist_ok=True)
    report = classification_report(y_true, y_pred, target_names=class_names, output_dict=True, zero_division=0)
    pd.DataFrame(report).transpose().to_csv(out/'classification_report.csv')
    pd.DataFrame(confusion_matrix(y_true, y_pred), index=class_names, columns=class_names).to_csv(out/'confusion_matrix.csv')
    pd.DataFrame([{'model': str(model_path), 'loss': float(loss), 'accuracy': float(accuracy), 'accuracy_percent': float(accuracy*100)}]).to_csv(out/'evaluation_summary.csv', index=False)
    print(f'Validation loss: {loss:.4f}')
    print(f'Validation accuracy: {accuracy*100:.2f}%')
    print(f'Results saved to: {out.resolve()}')

if __name__ == '__main__': main()
