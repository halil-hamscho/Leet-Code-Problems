import pandas as pd
"""
When we modify a column, we need to set it back with assignment since
employees["salary"] * 2 returns a Series with the new values
"""

def modifySalaryColumn(employees: pd.DataFrame) -> pd.DataFrame:
    employees["salary"] = employees["salary"] * 2

    return employees