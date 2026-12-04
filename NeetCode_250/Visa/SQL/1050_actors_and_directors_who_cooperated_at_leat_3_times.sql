"""
Table: ActorDirector

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| actor_id    | int     |
| director_id | int     |
| timestamp   | int     |
+-------------+---------+
timestamp is the primary key (column with unique values) for this table.
 

Write a solution to find all the pairs (actor_id, director_id) where the actor
has cooperated with the director at least three times.

Return the result table in any order.
"""

SELECT t.actor_id, t.director_id
FROM ActorDirector t
GROUP BY t.director_id, 
HAVING COUNT(t.actor_id) >= 3

