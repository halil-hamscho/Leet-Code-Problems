INSPECT TABLE
df.head(3)	    See the first 3 rows	                            DataFrame
df.tail(3)	    See the last 3 rows	                                DataFrame
df.sample(3)	See 3 randomly selected rows	                    DataFrame
df.info()	    Summarize columns, types, and non-missing counts	Prints information; returns None
df.describe()	Summarize numeric columns by default	            DataFrame
df.shape	    Check row and column counts	                        Tuple
df.dtypes	    Check each column’s data type	                    Series
df.columns	    Inspect column names	                            Index
df.index	    Inspect row labels	                                Index

.sort_values()
    - ascending=False -> largest to smallest
.drop_duplicates()
.dropna()
.fillna()

.astype()
pd.to_numeric()

.iloc[]
.loc[]

.groupby() -> returns Group By Object
    .size() -> count rows in each group (keeps missing)
        - adds an extra column 
        -produces one "size" column
    .count() -> counts non-missing values in the selected column
        - should do ex. ["amount"].count() to limit which column gets counted
    as_index = False -> keep the grouping. key as a column instead of using it as the index

.rename(columns={old_name: new_name})

.agg()
    - lets you request multiple calculations per group and name the output columns directly
        new_column_name = ("existing_column", "calculation")
    Ex. 
    employees.groupby("team", as_index=False).agg(
        average_salary=("salary", "mean"),
        highest_salary=("salary", "max),
    )

.merge() -> is the equivalent of a SQL join

.transform() -> calculates something for each group, then returns a value for every original row