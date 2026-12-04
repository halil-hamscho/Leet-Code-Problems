"""
Table: Orders

+-----------------+----------+
| Column Name     | Type     |
+-----------------+----------+
| order_number    | int      |
| customer_number | int      |
+-----------------+----------+
order_number is the primary key (column with unique values) for this table.
This table contains information about the order ID and the customer ID.
 

Write a solution to find the customer_number for 
the customer who has placed the largest number of orders.

MAX(o.customer_number) return the largest customer id not the customer with the largest count of orders
"""

SELECT o.customer_number
FROM Orders o
GROUP BY o.customer_number
ORDER BY COUNT(*) DESC
LIMIT 1