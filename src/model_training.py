import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("dataset/house_data.csv")

# Separate features and target
X = data[["Area", "Bedrooms", "Bathrooms"]]
y = data["Price"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create Linear Regression model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

# Display model coefficients
print("Model Training Completed!")

print("Coefficients:", model.coef_)
print("Intercept:", model.intercept_)