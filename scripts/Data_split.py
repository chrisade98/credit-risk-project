import pandas as pd
import os

# Define project paths
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
input_file = os.path.join(project_root, 'seeds', 'credit_data.csv')
output_dir = os.path.join(project_root, 'seeds')

def process_data():
    # 1. Load the master file
    # We specify dtypes to ensure IDs remain integers during the split
    df = pd.read_csv(input_file, dtype={'loan_id': int, 'customer_id': int})
    
    # 2. Run the same split logic
    customers = df[['customer_id', 'annual_income', 'debt_to_income', 'employment_years', 'home_ownership', 'education_level', 'marital_status', 'region']].drop_duplicates()
    loans = df[['loan_id', 'customer_id', 'application_date', 'loan_amount', 'credit_score', 'interest_rate', 'loan_term', 'loan_purpose']]
    outcomes = df[['loan_id', 'default_status', 'previous_defaults', 'num_open_accounts', 'total_credit_limit', 'last_updated']]

    # 3. Overwrite the relational seeds
    customers.to_csv(os.path.join(output_dir, 'customers.csv'), index=False)
    loans.to_csv(os.path.join(output_dir, 'loans.csv'), index=False)
    outcomes.to_csv(os.path.join(output_dir, 'loan_outcomes.csv'), index=False)
    
    print(f"Seeds successfully updated. Processed {len(df)} total records.")

if __name__ == "__main__":
    process_data()