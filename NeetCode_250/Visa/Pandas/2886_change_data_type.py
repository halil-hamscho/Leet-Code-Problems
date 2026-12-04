import pandas as pd

"""
grade column stored as floats, conver to integers
student_id int
name object
age int
grade float

    students["grade"] = students["grade"].astype("int64") CORRECT
    students["grade"] = students.astype("int64")          WRONG (since we are doing .astype for the whole dataframe)

    also pd.to_numeric() doesn't work here 
    since floats are already numbers, and numeric would only be good for turning 
    Strings to Numbers
    astype() is better when we want a specific type
"""

def changeDatatype(students: pd.DataFrame) -> pd.DataFrame:
    students["grade"] = students["grade"].astype("int64")
    return students