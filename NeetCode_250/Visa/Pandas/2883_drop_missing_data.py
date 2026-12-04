import pandas as pd

"""
name column has missing values
- dropna() method
"""
def dropMissingData(students: pd.DataFrame) -> pd.DataFrame:
    result = (
        students
        .dropna(subset=["name"])
    )
    return result