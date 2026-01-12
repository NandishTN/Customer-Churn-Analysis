import pandas as pd

# Load dataset
df = pd.read_csv("customer_churn.csv")

# Fill missing values
df.fillna(method="ffill", inplace=True)

# Churn rate by contract type
churn_by_contract = df.groupby("Contract")["Churn"].mean()
print(churn_by_contract)

# Churn vs complaints
complaint_churn = df.groupby("Complaints")["Churn"].mean()
print(complaint_churn)
