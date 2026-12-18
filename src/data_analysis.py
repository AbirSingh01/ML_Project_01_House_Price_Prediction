import pandas as pd

# Load dataset
data = pd.read_csv("dataset/house_data.csv")

# Display first five rows
print("First Five Rows:")
print(data.head())

# Display dataset information
print("\nDataset Information:")
data.info()

# Display statistical summary
print("\nStatistical Summary:")
print(data.describe())