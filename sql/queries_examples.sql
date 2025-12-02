-- TICKET MÉDIO POR SEMANA
SELECT
    d.year,
    d.week,
    ROUND(AVG(f.price + f.freight_value)::numeric, 2) AS avg_ticket
FROM fact_orders f
JOIN dim_date d
    ON f.date = d.date
GROUP BY d.year, d.week
ORDER BY d.year, d.week;

-- SLA MÉDIO POR ESTADO
SELECT
    c.customer_state,
    ROUND(AVG(
        DATE(o.order_delivered_customer_date)
        - DATE(o.order_purchase_timestamp)
    )::numeric, 2) AS avg_sla_days
FROM olist_olist_orders_dataset o
JOIN dim_customer c
    ON o.customer_id = c.customer_id
WHERE o.order_delivered_customer_date IS NOT NULL
GROUP BY c.customer_state
ORDER BY avg_sla_days;

-- TOP 10 PRODUTOS COM PIORES AVALIAÇÕES
SELECT
    f.product_id,
    dp.product_category_name_english,
    ROUND(AVG(f.review_score)::numeric, 2) AS avg_review
FROM fact_orders f
JOIN dim_product dp
    ON f.product_id = dp.product_id
GROUP BY f.product_id, dp.product_category_name_english
ORDER BY avg_review ASC
LIMIT 10;
