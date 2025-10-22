{{ config(materialized='table') }}

WITH last_click AS (
    SELECT
        user_pseudo_id,
        event_name,
        event_date,
        source,
        ROW_NUMBER() OVER(PARTITION BY user_pseudo_id ORDER BY event_date DESC) AS rn
    FROM {{ ref('stg_ga4_events') }}
    WHERE event_name = 'purchase'
)
SELECT *
FROM last_click
WHERE rn = 1
