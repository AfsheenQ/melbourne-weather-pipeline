select date,
        temp_max as max_temp_c,
        temp_min as min_temp_c,
from {{ source('melbourne_weather', 'raw_daily_weather') }}

