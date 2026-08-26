import pandas as pd
import yashalyze as yz


print("Yashalyze version:", yz.__version__)

# Load CSV
df = pd.read_csv("heart.csv")

print("\nDataset loaded successfully.")
print("Dataset shape:", df.shape)

# Automatic EDA
yz.analyze(df)
