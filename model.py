from sklearn.linear_model import LinearRegression
import numpy as np
import pickle

# Training data
sizes = np.array([1000, 1500, 2000, 2500]).reshape(-1, 1)
prices = np.array([200000, 300000, 400000, 500000])

# Create and train model
model = LinearRegression()
model.fit(sizes, prices)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved!")