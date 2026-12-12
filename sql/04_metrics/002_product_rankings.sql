-- Rank Products by Revenue

-- Now we'll use another window function: RANK()
with product_sales as (
   select p.product_id,p.product_name,
   sum(oi.quantity * oi.selling_price ) as revenue 
from order_items oi
join products p
on oi.product_id = p.product_id
group by p.product_id,
        p.product_name
)
select 
     product_id,
	product_name,
    round(revenue,2) as revenue,
    rank () over (order by revenue desc) as revenue_rank
from product_sales
order by revenue_rank;

-- Top 3 product in each categoriy
WITH product_sales AS (

    SELECT
        p.product_id,
        p.product_name,
        c.category_name,

        SUM(
            oi.quantity * oi.selling_price
        ) AS revenue

    FROM order_items oi

    JOIN products p
        ON oi.product_id = p.product_id

    JOIN categories c
        ON p.category_id = c.category_id

    GROUP BY
        p.product_id,
        p.product_name,
        c.category_name
),

ranked_products AS (

    SELECT
        *,
        RANK() OVER (
            PARTITION BY category_name
            ORDER BY revenue DESC
        ) AS category_rank

    FROM product_sales
)

SELECT
    category_name,
    product_name,
    ROUND(revenue, 2) AS revenue,
    category_rank

FROM ranked_products

WHERE category_rank <= 3

ORDER BY
    category_name,
    category_rank;