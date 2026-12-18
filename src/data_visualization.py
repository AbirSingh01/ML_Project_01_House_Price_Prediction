import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("dataset/house_data.csv")

# Create scatter plot
plt.scatter(data["Area"], data["Price"])

# Add labels and title
plt.xlabel("Area (sq. ft.)")
plt.ylabel("Price (₹)")
plt.title("House Area vs House Price")

# Display graph
plt.show()