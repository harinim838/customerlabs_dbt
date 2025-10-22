{{ config(materialized='table') }}

WITH first_click AS (
    SELECT
        user_pseudo_id,
        event_name,
        event_date,
        source,
        ROW_NUMBER() OVER(PARTITION BY user_pseudo_id ORDER BY event_date ASC) AS rn
    FROM {{ ref('stg_ga4_events') }}
    WHERE event_name = 'purchase'
)
SELECT *
FROM first_click
WHERE rn = 1
