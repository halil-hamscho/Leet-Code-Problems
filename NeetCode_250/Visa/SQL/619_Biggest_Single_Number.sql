"""
Table: MyNumbers

+-------------+------+
| Column Name | Type |
+-------------+------+
| num         | int  |
+-------------+------+
This table may contain duplicates (In other words, there is 
no primary key for this table in SQL).
Each row of this table contains an integer.
 

A single number is a number that appeared only once in the MyNumbers table.

Find the largest single number. If there is no single number, report null.

appeared only once -> DISTINCT
largest single number -> ORDER BY DESC LIMIT 1
"""

SELECT MAX(singles.num) as num
FROM (
    SELECT num
    FROM MyNumbers
    GROUP BY num
    HAVING COUNT(*) = 1
) AS singles


"""
Reason we can't use sorting is because if singles is an empty table, selecting returns zero rows
Sorting and LIMIT 1 cannot create a row

The outer MAX() creates nulls because we run an aggregate without GROUP BY 
"""
SELECT singles.num as num
FROM (
    SELECT num
    FROM MyNumbers
    GROUP BY num
    HAVING COUNT(*) = 1
) AS singles
ORDER BY singles.num DESC
LIMIT 1
