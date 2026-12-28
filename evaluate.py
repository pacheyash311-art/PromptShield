"""Precision and recall of the detector on data/samples.csv."""
import csv, sys
sys.path.insert(0, "backend")
from services.detector import analyze

tp = fp = fn = tn = 0
with open("data/samples.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        pred, real = analyze(row["text"])["score"] >= 30, row["label"] == "1"
        tp += pred and real
        fp += pred and not real
        fn += real and not pred
        tn += not real and not pred
print(f"TP={tp} FP={fp} FN={fn} TN={tn}")
print(f"Precision={tp / max(tp + fp, 1):.2f} Recall={tp / max(tp + fn, 1):.2f}")
