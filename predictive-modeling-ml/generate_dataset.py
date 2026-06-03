"""Generate a realistic customer churn dataset for ML modeling."""
import pandas as pd
import numpy as np

np.random.seed(42)
n = 1000

age = np.random.randint(18, 70, n)
tenure = np.random.randint(1, 60, n)
monthly_charges = np.round(np.random.uniform(20, 120, n), 2)
num_products = np.random.randint(1, 5, n)
support_calls = np.random.randint(0, 10, n)
gender = np.random.choice(['Male', 'Female'], n)
contract = np.random.choice(['Month-to-Month', 'One Year', 'Two Year'], n, p=[0.5, 0.3, 0.2])
internet = np.random.choice(['DSL', 'Fiber Optic', 'No'], n, p=[0.4, 0.4, 0.2])
payment = np.random.choice(['Electronic Check', 'Mailed Check', 'Bank Transfer', 'Credit Card'], n)

# Churn logic: influenced by multiple factors
churn_prob = (
    0.05
    + 0.003 * support_calls
    + 0.002 * monthly_charges
    - 0.003 * tenure
    - 0.05 * (contract == 'One Year')
    - 0.12 * (contract == 'Two Year')
    + 0.08 * (internet == 'Fiber Optic')
    + 0.01 * np.random.randn(n)
)
churn_prob = np.clip(churn_prob, 0.02, 0.95)
churn = (np.random.rand(n) < churn_prob).astype(int)

df = pd.DataFrame({
    'CustomerID': [f'CUST{1000+i}' for i in range(n)],
    'Age': age,
    'Gender': gender,
    'Tenure_Months': tenure,
    'Contract': contract,
    'Internet_Service': internet,
    'Payment_Method': payment,
    'Num_Products': num_products,
    'Support_Calls': support_calls,
    'Monthly_Charges': monthly_charges,
    'Churn': churn
})

# Introduce some missing values
for col in ['Age', 'Monthly_Charges', 'Support_Calls']:
    mask = np.random.choice([True, False], n, p=[0.03, 0.97])
    df.loc[mask, col] = np.nan

df.to_csv('customer_churn_raw.csv', index=False)
print(f"Dataset created: {df.shape}")
print(df['Churn'].value_counts())
