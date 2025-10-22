{{ config(materialized='view') }}

SELECT
    event_date,
    event_name,
    user_pseudo_id,
    traffic_source.source AS source,
    traffic_source.medium AS medium,
    geo.country AS country,
    event_params.key AS param_key,
    event_params.value.string_value AS param_value
FROM
    `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`,
    UNNEST(event_params) AS event_params
WHERE
    _TABLE_SUFFIX BETWEEN '20201001' AND '20201031'
