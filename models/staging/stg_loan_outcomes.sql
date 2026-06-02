select
    loan_id,
    default_status,
    previous_defaults,
    num_open_accounts,
    total_credit_limit,
    last_updated
from {{ source('credit_risk', 'loan_outcomes') }}