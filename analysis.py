import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/superstore.csv", encoding="latin1")

# Preview the data
print(df.head())
print(df.info())
print (df.describe())