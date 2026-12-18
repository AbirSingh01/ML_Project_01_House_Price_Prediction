import pandas as pd
import joblib

# Load saved model
model = joblib.load("models/house_price_model.pkl")

print("Model loaded successfully!")

# Take new house details
new_house = pd.DataFrame({
    "Area": [2000],
    "Bedrooms": [3],
    "Bathrooms": [2]
})

# Predict house price
predicted_price = model.predict(new_house)

print("\nHouse Details:")
print(new_house)

print("\nPredicted House Price:")
print(f"₹{predicted_price[0]:,.2f}")