import pandas as pd

"""
remove duplicate email rows
keep first occurrence

.drop_duplicates() -> returns a DataFrame
subset -> specifically chooses the column
didn't use it but keep="last" would keep the last occurence
"""

def dropDuplicateEmails(customers: pd.DataFrame) -> pd.DataFrame:
    result = (
        customers
        .drop_duplicates(subset=["email"])
    )
    return result