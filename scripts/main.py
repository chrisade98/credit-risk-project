import pandas as pd
import os

# 1. Get the directory where this script is located (credit_risk_model/scripts)
script_dir = os.path.dirname(os.path.abspath(__file__))

# 2. Get the project root (credit_risk_model)
project_root = os.path.dirname(script_dir)

# 3. Define paths based on your actual structure
# Assumes you have created a 'raw_data' folder at the same level as 'seeds'
# Change 'raw_data' to 'seeds'
input_file = os.path.join(project_root, 'seeds', 'credit_data.csv')
output_dir = os.path.join(project_root, 'seeds')

# 4. Load the data
df = pd.read_csv(input_file)

# 5. SPLIT LOGIC: Creating the three new dataframes
# Customers CSV
customers = df[['customer_id', 'annual_income', 'debt_to_income', 'employment_years', 'home_ownership', 'education_level', 'marital_status', 'region']].drop_duplicates()

# Loans CSV
loans = df[['loan_id', 'customer_id', 'application_date', 'loan_amount', 'credit_score', 'interest_rate', 'loan_term', 'loan_purpose']]

# Loan Outcomes CSV
outcomes = df[['loan_id', 'default_status', 'previous_defaults', 'num_open_accounts', 'total_credit_limit', 'last_updated']]

# 6. Save to seeds folder
customers.to_csv(os.path.join(output_dir, 'customers.csv'), index=False)
loans.to_csv(os.path.join(output_dir, 'loans.csv'), index=False)
outcomes.to_csv(os.path.join(output_dir, 'loan_outcomes.csv'), index=False)

print("Data split successfully into seeds/ folder!")