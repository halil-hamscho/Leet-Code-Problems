- DataFrame: a two dimensional table with named columns and row index labels

- Series: A one-dimensional collection of values with index labels such as a single column

- Shape: The dimensions of the data (rows, columns) for DataFrame, (length,) for Series

- Column selection: Choose columns by name
        - prices["volume"] -> returns a Series
        - prices[["volume]] -> Returns a one column DataFrame
        - [prices["volume"]] -> A python list containg a list containing a Series
        - prices["symbol", "volume"] -> returns a DataFrame

- Boolean masks: comparisons produce True or False for each row

- Filtering: Uses a boolean mask to keep matching rows. Original labels remain

- .loc: Select or update data using row labels or conditions and column names
    - select the row at position x
    - iloc[0] position 0 (first row)
    iloc slicing [start:stop] includes start, excludes stop
    .iloc[rows, column_position]
    - uses integer position, not column label
    Ex. ranked.iloc[0:2, [1]] -> 0, 1 rows and [1] column that turns to DataFrame

- .loc
    - select the row at index label x
    - loc[0] position with index label 0
    loc[row_condition, column_label]
    - uses column label so 
    ranked.loc[2:1, ["volume"]]
    in this case .loc is inclusive for both start and end

- Multiple Conditions
    - Combine boolean masks using & for "and" and | for "or
    - put parentheses around each comparison

- Assignment: Set selected cells, create a column, or replace an existing column
    prices["fee"] = pd.Series([10, 20, 30], index=[0, 1, 2])

- Vectorized Calculations
    prices["price"] * 2 -> Returns a Series with the same index

- Calculated Columns:
    store calculation results, they do not automatically update when source values change

- Index Alignment: Pandas matches Series values by index label during assignment

- Missing Values: 
    - detect with .isna()
    - replace with .fillna()

- .drop_duplicates()
    - returns a DataFrame with repeated rows removed keeping first occurence by default
    - only certain columns subset=[]
    - last occurence instead keep="last"

- groups = orders.groupby(column_name)
    groupby() -> returns a GroupBy Object, still need to request calculation

