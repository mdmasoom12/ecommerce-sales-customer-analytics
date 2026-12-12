-- Total customers
select count(distinct customer_id) as active_customers
from customers;

-- Customers with the most orders 
select 
   c.customer_id,
   c.customer_name,
   count(o.order_id)as total_orders
from customers c
join orders o
on c.customer_id = o.customer_id
group by c.customer_id,
         c.customer_name
order by total_orders desc
limit 10;

-- Top customers by spending
select 
    c.customer_id,
    c.customer_name,
    round(sum(oi.quantity * oi.selling_price ),2) as total_revenue
from customers c
join orders o
on c.customer_id = o.customer_id
join order_items oi
on o.order_id = oi.order_id
group by c.customer_id, c.customer_name
order by total_revenue desc
limit 10;

-- Customers who ordered more than 5 times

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
HAVING COUNT(o.order_id) > 5
ORDER BY total_orders DESC;
