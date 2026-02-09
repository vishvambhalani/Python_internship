# House Price Prediction - Beginner Friendly
# No sklearn, no theta, no advanced functions

import pandas as pd

# -----------------------------
# STEP 1: Load CSV file
# -----------------------------
data = pd.read_csv("house_data.csv")

# -----------------------------
# STEP 2: Convert Location to numbers
# City = 2, Suburb = 1, Rural = 0
# -----------------------------
data["Location"] = data["Location"].map({
    "City": 2,
    "Suburb": 1,
    "Rural": 0
})

# -----------------------------
# STEP 3: Take one feature only (Size)
# Simple Linear Regression
# -----------------------------
size = data["Size"]
price = data["Price"]

# -----------------------------
# STEP 4: Calculate Mean values
# -----------------------------
mean_size = size.mean()
mean_price = price.mean()

# -----------------------------
# STEP 5: Calculate slope (m) and intercept (c)
# Formula:
# m = Σ((x - x̄)(y - ȳ)) / Σ((x - x̄)²)
# c = ȳ - m * x̄
# -----------------------------
numerator = 0
denominator = 0

for i in range(len(size)):
    numerator += (size[i] - mean_size) * (price[i] - mean_price)
    denominator += (size[i] - mean_size) ** 2

m = numerator / denominator
c = mean_price - m * mean_size

# -----------------------------
# STEP 6: Predict prices
# y = m*x + c
# -----------------------------
predicted_prices = []

for i in range(len(size)):
    predicted_price = m * size[i] + c
    predicted_prices.append(predicted_price)

# -----------------------------
# STEP 7: Calculate simple error
# -----------------------------
total_error = 0

for i in range(len(price)):
    total_error += abs(price[i] - predicted_prices[i])

mean_error = total_error / len(price)

print("Slope (m):", m)
print("Intercept (c):", c)
print("Mean Error:", mean_error)

# -----------------------------
# STEP 8: Predict new house price
# -----------------------------
# Example: Size = 1000 sqft
new_size = 1000
new_price = m * new_size + c

print("Predicted price for 1000 sqft house:", int(new_price))