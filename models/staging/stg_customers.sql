select
    customer_id,
    annual_income,
    debt_to_income,
    employment_years,
    home_ownership,
    education_level,
    marital_status,
    region
from {{ source('credit_risk', 'customers') }}