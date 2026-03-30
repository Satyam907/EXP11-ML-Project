# preprocess.py

import pandas as pd

# Load dataset
data = pd.read_csv("data.csv")

# Handle missing values
data = data.fillna(data.mean(numeric_only=True))

# Encode categorical data
data = pd.get_dummies(data)

# Save processed data
data.to_csv("processed_data.csv", index=False)

print("Data preprocessing completed successfully!")