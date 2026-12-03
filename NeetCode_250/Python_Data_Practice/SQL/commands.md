Logical Processing Order:
FROM / JOIN / ON -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY

COUNT() are calculated for each group after WHERE filters the rows and before HAVING filters the groups

SELECT: columns to return
    - SUM()
    - AS: names an output column

FROM: table to read
    - alias -> FROM transactions t: t is the alias

WHERE: rows to keep
    - filters individual rows before aggregation
    - IS NULL

ORDER BY: sort the result
    - DESC: descending

GROUP BY: puts rows with the same value into a group, so aggregates calculate one result per group

HAVING: filters groups after aggregation

INNER JOIN: returns matching rows from 2 tables
    - ON defines the match

LEFT JOIN: keeps every row from the left table. unmatched right-side columns become NULL
    Note:
        LEFT JOIN preserves every row from the left table. 
        ON determines which right-side rows match
        NO match means NULLs in the right-side columns.
        WHERE filters the joined result and can remove preserved rows

ON vs. WHERE
    - ON determines what qualifies as a match
    - WHERE filters the rows after the join

COUNT(*): counts rows
COUNT(column): counts non-NULL values
COUNT(DISTINCT column): counts unique, non-NULL values


