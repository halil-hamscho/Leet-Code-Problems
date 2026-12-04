"""

Table: Person

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| id          | int     |
| email       | varchar |
+-------------+---------+
id is the primary key (column with unique values) for this table.
Each row of this table contains an email. The emails will not contain uppercase letters.
 
Write a solution to report all the duplicate emails. 
Note that it's guaranteed that the email field is not NULL.
"""

SELECT p.email
FROM Person p
GROUP BY p.email
HAVING COUNT(*) > 1