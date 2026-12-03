import pandas as pd

"""
.iloc[0:3] iloc splicing
.head(3)
"""

def selectFirstRows(employees: pd.DataFrame) -> pd.DataFrame:
   return employees.iloc[0:3] 