"""
Table: Teacher

+-------------+------+
| Column Name | Type |
+-------------+------+
| teacher_id  | int  |
| subject_id  | int  |
| dept_id     | int  |
+-------------+------+
(subject_id, dept_id) is the primary key (combinations of columns with unique values) 
of this table.
Each row in this table indicates that the teacher with teacher_id teaches the subject 
subject_id in the department dept_id.
 

Write a solution to calculate the number of unique subjects 
each teacher teaches in the university.

Intuition:
- Make teacher buckets, then count each distinct subject each teacher teaches
"""

SELECT t.teacher_id, COUNT(DISTINCT t.subject_id)
FROM Teacher t
GROUP BY t.teacher_id