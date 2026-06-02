select
    customer_id,
    count(*) as record_count
from {{ ref('stg_customers') }} -- Or your source table
group by 1
having count(*) > 1