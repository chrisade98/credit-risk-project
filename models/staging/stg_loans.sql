select
    loan_id,
    customer_id,
    application_date,
    loan_amount,
    credit_score,
    interest_rate,
    loan_term,
    loan_purpose
from {{ source('credit_risk', 'loans') }}