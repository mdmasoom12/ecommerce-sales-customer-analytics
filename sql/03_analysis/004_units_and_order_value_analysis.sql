 -- Total Quantity Sold
 select sum(quantity) as total_units_sold
 from order_items;
 
 
 -- Best-Selling Products by Quantity
 select p.product_name,
 sum(oi.quantity) as units_sold
 from order_items oi
 join products p
       on oi.product_id = p.product_id
group by p.product_name,p.product_id
order by units_sold desc limit 10 ;

 -- Average Order Value
 
 SELECT
    ROUND(
        SUM(oi.quantity * oi.selling_price)
        / COUNT(DISTINCT oi.order_id),
        2
    ) AS average_order_value
FROM order_items oi;