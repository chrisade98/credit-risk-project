import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

# Define the master file path relative to the script's location
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
master_file = os.path.join(project_root, 'seeds', 'credit_data.csv')

def generate_data(num_rows=50):
    # 1. Find the current max IDs to ensure uniqueness
    if os.path.exists(master_file):
        existing_df = pd.read_csv(master_file)
        start_loan_id = int(existing_df['loan_id'].max()) + 1
        start_cust_id = int(existing_df['customer_id'].max()) + 1
    else:
        start_loan_id = 1001
        start_cust_id = 5000

    # 2. Generate data
    data = {
        'loan_id': range(start_loan_id, start_loan_id + num_rows),
        'customer_id': range(start_cust_id, start_cust_id + num_rows),
        'application_date': [datetime.now().strftime('%Y-%m-%d') for _ in range(num_rows)],
        'loan_amount': np.random.randint(1000, 50000, size=num_rows),
        'credit_score': np.random.randint(300, 850, size=num_rows),
        'interest_rate': np.round(np.random.uniform(3.0, 25.0, size=num_rows), 2),
        'loan_term': np.random.choice([12, 36, 60], size=num_rows),
        'default_status': np.random.choice([0, 1], size=num_rows, p=[0.8, 0.2]),
        'annual_income': np.random.randint(20000, 150000, size=num_rows),
        'debt_to_income': np.round(np.random.uniform(0.1, 0.6, size=num_rows), 2),
        'employment_years': np.random.randint(0, 30, size=num_rows),
        'home_ownership': np.random.choice(['RENT', 'OWN', 'MORTGAGE'], size=num_rows),
        'loan_purpose': np.random.choice(['DEBT_CONSOLIDATION', 'HOME_IMP', 'MEDICAL', 'PERSONAL'], size=num_rows),
        'previous_defaults': np.random.choice([0, 1, 2], size=num_rows, p=[0.9, 0.08, 0.02]),
        'num_open_accounts': np.random.randint(1, 15, size=num_rows),
        'total_credit_limit': np.random.randint(5000, 100000, size=num_rows),
        'region': np.random.choice(['NORTH', 'SOUTH', 'EAST', 'WEST'], size=num_rows),
        'education_level': np.random.choice(['BACHELORS', 'MASTERS', 'HIGH_SCHOOL', 'PHD'], size=num_rows),
        'marital_status': np.random.choice(['SINGLE', 'MARRIED', 'DIVORCED'], size=num_rows),
        'last_updated': [datetime.now().strftime('%Y-%m-%d %H:%M:%S') for _ in range(num_rows)]
    }

    df = pd.DataFrame(data)
    
    # 3. Append logic
    file_exists = os.path.exists(master_file)
    df.to_csv(master_file, mode='a', index=False, header=not file_exists)
    
    print(f"Appended {num_rows} unique records starting at Loan ID: {start_loan_id}")

if __name__ == "__main__":
    generate_data()