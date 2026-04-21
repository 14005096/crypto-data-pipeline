SELECT
    symbol,
    COUNT(*) AS total_records,
    AVG(price) AS avg_price,
    MAX(price) AS max_price,
    MIN(price) AS min_price

FROM {{ ref('stg_crypto_prices') }}

GROUP BY symbol