import pandas as pd

"""
more than 100 kilograms (weight)
sorted by weight (descending order)
return only name

remember we want to return a dataframe so

result[["name"]] (DataFrame) vs result["name"] (Series)

also method chaining
"""
def findHeavyAnimals(animals: pd.DataFrame) -> pd.DataFrame:
    result = (
        animals
        .loc[animals["weight"] > 100]
        .sort_values("weight", ascending=False)
    )
    return result[["name"]]
