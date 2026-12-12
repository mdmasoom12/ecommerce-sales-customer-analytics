-- Month-over-Month Growth %

-- Now let's calculate the growth rate.
WITH monthly_sales AS (

    SELECT
        DATE_FORMAT(o.order_date, '%Y-%m') AS month,

        SUM(
            oi.quantity * oi.selling_price
        ) AS revenue

    FROM orders o

    JOIN order_items oi
        ON o.order_id = oi.order_id

    WHERE o.order_status = 'Delivered'

    GROUP BY DATE_FORMAT(o.order_date, '%Y-%m')
),

monthly_growth AS (

    SELECT
        month,
        revenue,

        LAG(revenue) OVER (
            ORDER BY month
        ) AS previous_revenue

    FROM monthly_sales
)

SELECT
    month,

    ROUND(revenue, 2) AS revenue,

    ROUND(previous_revenue, 2) AS previous_revenue,

    ROUND(
        (
            (revenue - previous_revenue)
            / previous_revenue
        ) * 100,
        2
    ) AS growth_percentage

FROM monthly_growth

ORDER BY month;