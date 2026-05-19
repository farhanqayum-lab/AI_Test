import numpy as np
import pandas as pd

# Reproducibility
np.random.seed(42)

# Number of samples
n_samples = 1000

# Simulated input features
age = np.random.randint(18, 70, n_samples)
income = np.random.normal(50000, 15000, n_samples)
experience = np.random.randint(0, 40, n_samples)

# Noise
noise = np.random.normal(0, 5000, n_samples)

# Simulated target variable
# Example: salary prediction model
salary = (
    2000
    + (age * 300)
    + (experience * 1500)
    + (income * 0.4)
    + noise
)

# Change data frame to list of dictionaries
data_list = [
    {"age": age[i], "income": income[i], "experience": experience[i], "salary": salary[i]}
    for i in range(n_samples)
]

# show the complete data
print(data_list[:5])


# what is the purpose of this command. AI?

import csv

# what is the purpose of this code. AI?

with open("simulated_model_data.csv", "w", newline="") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=["age", "income", "experience", "salary"])
    writer.writeheader()
    for row in data_list:
        writer.writerow(row)
# print the complete path file

print("\nDataset saved as simulated_model_data.csv")
