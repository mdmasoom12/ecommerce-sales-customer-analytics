-- Customers by Gender
select gender, count(*) as total from customers group by gender;
select state, count(*) as total_customers from customers group by state;

-- Products by Category

select
c.category_name, 
count(p.product_id) as total_products 
from categories c
join products p
on c.category_id = p.category_id 
group by c.category_name
order by total_products desc; 


SELECT
    c.category_name,
    COUNT(p.product_id) AS total_products
FROM categories c
JOIN products p
    ON c.category_id = p.category_id
GROUP BY c.category_name
ORDER BY total_products DESC;

-- Average Product Price by Category

select c.category_name, 
avg(p.product_id )as total_price 
from categories c
join products p
on c.category_id=p.category_id
group by c.category_name
order by total_price desc;