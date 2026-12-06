
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Load dataset
df = pd.read_csv("soil_dataset.csv", sep="\t")
df.columns = df.columns.str.strip()

print("Columns:", df.columns.tolist())

# Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Convert input features into numeric values
features = ["sand_pct", "silt_pct", "clay_pct"]
df[features] = df[features].apply(pd.to_numeric, errors="coerce")

# Remove rows with missing values
df = df.dropna(subset=features + ["soil_type"])

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nTotal rows after cleaning:", len(df))

# Separate features and target
X = df[features]
y = df["soil_type"]

# Split dataset
Xtr, Xte, ytr, yte = train_test_split(
    X, y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

# Define models
models = {
    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        random_state=42
    ),
    "Neural Network": MLPClassifier(
        hidden_layer_sizes=(40, 40),
        max_iter=500,
        random_state=42
    )
}

# Train and compare models
best, best_acc, best_name = None, 0, ""

for name, m in models.items():
    m.fit(Xtr, ytr)

    acc = accuracy_score(yte, m.predict(Xte))

    print(name, "accuracy:", round(acc * 100, 2), "%")

    if acc > best_acc:
        best = m
        best_acc = acc
        best_name = name

# Best model
print("\nBest model:", best_name)

pred = best.predict(Xte)

print("\nClassification Report:")
print(classification_report(yte, pred))

# Confusion matrix
cm = confusion_matrix(yte, pred, labels=best.classes_)

plt.figure(figsize=(10, 8))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    xticklabels=best.classes_,
    yticklabels=best.classes_,
    cmap="YlOrBr"
)

plt.title(f"Confusion Matrix: {best_name}")
plt.tight_layout()
plt.savefig("confusion_matrix.png", dpi=150)

# Save trained model
joblib.dump(best, "soil_model.pkl")

print("\nSaved soil_model.pkl and confusion_matrix.png")
