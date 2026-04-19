import pandas as pd
# Load dataset
df = pd.read_csv("patient_data.csv")
# Disease frequency
print(df["disease"].value_counts())
# Treatment cost statistics
print(df["treatment_cost"].mean())
# Group patients by doctor
print(df.groupby("doctor").size())