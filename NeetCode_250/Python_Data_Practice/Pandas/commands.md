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
.drop_duplicates()
.dropna()
.fillna()

.astype()
pd.to_numeric()

.iloc[]
.loc[]