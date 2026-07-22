

select EXTRACT(YEAR FROM date) as year,
        EXTRACT(MONTH FROM date) as month_int,
        FORMAT_DATE('%B', date) as month,
        ROUND(AVG(max_temp_c), 2) as avg_max_temp,
        ROUND(AVG(min_temp_c), 2) as avg_min_temp,
        ROUND(MAX(max_temp_c), 2) as max_temp,
        ROUND(MIN(min_temp_c), 2) as min_temp
from {{ ref('stg_melbourne_weather')}}
Group by 1, 2, 3 Order by 1, 2

