import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Load dataset
df = pd.read_csv("Dataset/student_performance_dataset.csv")

# Create target column
df["Pass"] = df["G3"].apply(lambda x: 1 if x >= 10 else 0)

# Select ONLY required columns
features = ["age", "studytime", "failures", "absences", "G1", "G2"]
df = df[features + ["Pass"]]

# Split features & target
X = df[features]
y = df["Pass"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(
    n_estimators=300,
    random_state=42
)
model.fit(X_train, y_train)

# Save model
os.makedirs("Model", exist_ok=True)
joblib.dump(model, "Model/student_model.pkl")

print("✅ Student Performance model trained successfully")
