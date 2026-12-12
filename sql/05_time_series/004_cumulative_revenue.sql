-- Running Revenue

-- Next, let's calculate cumulative revenue throughout the year.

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
)

SELECT
    month,

    ROUND(revenue, 2) AS monthly_revenue,

    ROUND(
        SUM(revenue) OVER (
            ORDER BY month
        ),
        2
    ) AS running_revenue

FROM monthly_sales
ORDER BY month;