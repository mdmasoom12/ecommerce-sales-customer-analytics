
-- Let's move to Advanced SQL Analytics — Monthly Sales & Growth.
-- This is one of the most important sections for your project.
-- Monthly Revenue 
select 
   Date_Format(o.order_date ,'%Y-%m') as month,
   round(sum(oi.quantity * oi.selling_price),2) as Revenue
   from orders o
   join order_items oi
   on o.order_id = oi.order_id 
   where o.order_status ='Delivered'
   group by Date_Format(o.order_date, '%Y-%m')
   order by month;
   
-- Monthly Orders

select 
date_format(order_date,'%Y-%m') as Month,
count(*) as total_orders
from orders
where order_status='Delivered'
group by date_format(order_date,'%Y-%m')
order by Month;