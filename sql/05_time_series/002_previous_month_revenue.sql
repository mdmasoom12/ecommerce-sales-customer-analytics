
-- Now we'll use the LAG() window function.

-- What is LAG()?

-- It looks at the previous row.

-- Example:

-- Month       Revenue      Previous Revenue
-- ------------------------------------------
-- Jan         100000       NULL
-- Feb         120000       100000
-- Mar         110000       120000
-- Apr         150000       110000

-- Monthly Revenue + Previous Month
with monthly_sales as(
select 
    date_format( o.order_date ,'%Y-%m')as Month,
    round(sum(oi.quantity* oi.selling_price),2) as Revenue
from orders o
join order_items oi
on o.order_id = oi.order_id
where o.order_status ='Delivered'
group by date_format(o.order_date,'%Y-%m')
)
select 
   Month, 
   round(Revenue,2)as Revenue,
   round (lag(Revenue) over (order by Month),2)as Previous_month_revenue
from monthly_sales
order by Month;