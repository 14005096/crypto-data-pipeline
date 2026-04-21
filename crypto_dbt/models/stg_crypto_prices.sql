SELECT
    symbol,

    -- rename for clarity
    price_usd AS price,

    -- standardize timestamp
    

    -- derived column: price bucket
    CASE 
        WHEN price_usd > 50000 THEN 'high'
        WHEN price_usd > 10000 THEN 'medium'
        ELSE 'low'
    END AS price_category

FROM public.crypto_prices