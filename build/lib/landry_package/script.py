import pandas as pd
from test_algo_landry import agg_by_group, sort_by_column, filter_by_condition

file_path = 'cardata.csv'

df =  pd.read_csv(file_path, delimiter=';')
print("Original DataFrame:")
print(df.head())


def agg_by_group(df, group_col, agg_col, agg_func):
	"""
	Aggregates a DataFrame by a group column and applies an aggregation function to another column.
	"""
	return df.groupby(group_col)[agg_col].agg(agg_func).reset_index()

# Example usage of agg_by_group
agg_df = agg_by_group(df, group_col='Seller_Type', agg_col='Selling_Price', agg_func='mean')
print("\nAggregated DataFrame (Mean Selling Price by Seller Type):")
print(agg_df)


# Example usage of sort_by_column
sorted_df = sort_by_column(df, sort_col='Selling_Price', ascending=False)
print("\nSorted DataFrame (by Selling Price descending):")
print(sorted_df.head())


# Example usage of filter_by_condition
filtered_df = filter_by_condition(df, filter_col='Year', condition=lambda x: x > 2015)
print("\nFiltered DataFrame (Year > 2015):")
print(filtered_df)