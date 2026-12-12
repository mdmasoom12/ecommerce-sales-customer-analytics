-- Monthly Revenue
select 
   Year(o.order_date) as Year,
   Month(o.order_date) as Month,
   round(sum(p.quantity * p.selling_price),2) as Total_Revenue
from orders o
join order_items p
on o.order_id = p.order_id
where o.order_status ='Delivered'
group by Year(o.order_date),
         Month(o.order_date)
order by 
    Year,Month;
    
    
 -- Monthly Number of Orders
select 
  Year(order_date) as Year,
  Month(order_date) as Month,
  count(*) as Total_orders
from orders
group by Year(order_date),
         Month(order_date)
order by 
  Year,Month;
  
-- Revenue by Year
select 
    Year(o.order_date) as Year,
    round(sum(p.quantity * p.selling_price),2) as Revenue
from orders o
join order_items p
on 
   o.order_id = p.order_id

where o.order_status ='delivered'
group by 
   Year(o.order_date)
order by Year;

-- Revenue by City

SELECT
    o.shipping_city,
    ROUND(SUM(p.quantity * p.selling_price), 2) AS revenue
FROM orders o
join order_items p
    ON o.order_id = p.order_id
WHERE o.order_status = 'Delivered'
GROUP BY o.shipping_city
ORDER BY revenue DESC;

-- Revenue by Payment Method

select p.payment_method,
       round(sum(oi.quantity * oi.selling_price),2) as Revenue
from payments p
join order_items oi
on p.order_id = oi.order_id
where p.payment_status = 'Success'
group by p.payment_method
order by Revenue desc;

-- Product Profitability
select
   product_id,
   product_name,
   brand,
   price,
   cost,
   round(price - cost, 2) as Profit
   from products
   order by profit desc
   limit 10;
   
   

