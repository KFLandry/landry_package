import pandas as pd

import landry_package.test_algo_landry as algo

file_path = 'cardata.csv'

df =  pd.read_csv(file_path, delimiter=';')
print("Original DataFrame:")
print(df.head())

# Example usage of agg_by_group
agg_df = algo.agg_by_group(df, group_col='Seller_Type', agg_col='Selling_Price', agg_func='mean')
print("\nAggregated DataFrame (Mean Selling Price by Seller Type):")
print(agg_df)


# Example usage of sort_by_column
sorted_df = algo.sort_by_column(df, sort_col='Selling_Price', ascending=False)
print("\nSorted DataFrame (by Selling Price descending):")
print(sorted_df.head())


# Example usage of filter_by_condition
filtered_df = algo.filter_by_condition(df, filter_col='Year', condition=lambda x: x > 2015)
print("\nFiltered DataFrame (Year > 2015):")
print(filtered_df)