import pandas as pd
"""
Again, even 
products["quantity] -> select column
.fillna(0) -> returns a Series with updated values filled in
we need to assign it back to the column
"""

def fillMissingValues(products: pd.DataFrame) -> pd.DataFrame:
    products["quantity"] = products["quantity"].fillna(0)
    return products