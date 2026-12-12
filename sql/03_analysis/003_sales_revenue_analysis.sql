-- TOTAL REVENUE
select round(sum(quantity * selling_price),2) as total_revenue
from order_items;

-- Revenue by Category
select c.category_name,
round(sum(oi.quantity * oi.selling_price),2) as total_revenue
from order_items oi
join products p
on oi.product_id=p.product_id
join categories c

on c.category_id = p.category_id 
group by c.category_name
order by total_revenue desc;


-- Top 10 Products by Revenue

select  p.product_name, p.brand,
ROUND(SUM(oi.quantity * oi.selling_price), 2) AS revenue
from order_items oi
join products p
on oi.product_id=p.product_id
group by p.product_id,  p.product_name,  p.brand
order by revenue desc limit 10;



