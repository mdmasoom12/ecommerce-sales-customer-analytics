-- SQL — Customer Segmentation
SELECT
    c.customer_id,
    c.customer_name,
    ROUND(SUM(oi.quantity * oi.selling_price), 2) AS total_spending
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY
    c.customer_id,
    c.customer_name
ORDER BY total_spending DESC;

-- — Add Customer Segments
-- What CASE does

-- It works like an IF / ELSE statement:
--       Spending >= ₹100,000
--         ↓
--     High Value

-- Spending >= ₹50,000
--         ↓
--    Medium Value

-- Otherwise
--         ↓
--     Low Value

select 
   c.customer_id,
   c.customer_name,
    round (sum(oi.quantity * oi.selling_price ),2) as total_spending,
   case 
    when (sum(oi.quantity * oi.selling_price )) >=100000
      then 'High Value'
    when(sum(oi.quantity * oi.selling_price )) >=50000
      then 'Medium Value'
      else 'Low Value'
   end as customer_segment
from customers c
join orders o 
on c.customer_id = o.customer_id
join order_items oi
on oi.order_id = o.order_id
group by  c.customer_id,
          c.customer_name
          
order by customer_segment desc;


-- Customers in Each Segment
WITH customer_spending AS (

    SELECT
        c.customer_id,
        c.customer_name,

        SUM(
            oi.quantity * oi.selling_price
        ) AS total_spending

    FROM customers c

    JOIN orders o
        ON c.customer_id = o.customer_id

    JOIN order_items oi
        ON o.order_id = oi.order_id

    GROUP BY
        c.customer_id,
        c.customer_name
)

SELECT

    CASE
        WHEN total_spending >= 100000
            THEN 'High Value'

        WHEN total_spending >= 50000
            THEN 'Medium Value'

        ELSE 'Low Value'
    END AS customer_segment,

    COUNT(*) AS total_customers

FROM customer_spending

GROUP BY customer_segment

ORDER BY total_customers DESC;



-- Find Repeat Customers

SELECT
    c.customer_id,
    c.customer_name,
    COUNT(o.order_id) AS total_orders

FROM customers c

JOIN orders o
    ON c.customer_id = o.customer_id

GROUP BY
    c.customer_id,
    c.customer_name

HAVING COUNT(o.order_id) > 1

ORDER BY total_orders DESC;


-- Count Repeat Customers
select count(*) as repeat_customers
from (select customer_id from orders group by customer_id
having count(order_id)>1)
as repeat_customers;


