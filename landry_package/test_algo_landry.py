import pandas as pd

def agg_by_group (data: pd.DataFrame, group_col: str, agg_col: str, agg_func: str) -> pd.DataFrame:
    """
    Aggregates a DataFrame by a specified group column using a specified aggregation function on another column.

    Parameters:
    data (pd.DataFrame): The input DataFrame to aggregate.
    group_col (str): The column name to group by.
    agg_col (str): The column name to aggregate.
    agg_func (str): The aggregation function to use (e.g., 'sum', 'mean', 'max', 'min').

    Returns:
    pd.DataFrame: A DataFrame with the grouped and aggregated results.
    """
    aggregated_data = data.groupby(group_col)[agg_col].agg(agg_func).reset_index()
    return aggregated_data

def sort_by_column(data: pd.DataFrame, sort_col: str, ascending: bool = True) -> pd.DataFrame:
    """
    Sorts a DataFrame by a specified column.

    Parameters:
    data (pd.DataFrame): The input DataFrame to sort.
    sort_col (str): The column name to sort by.
    ascending (bool): Whether to sort in ascending order. Default is True.

    Returns:
    pd.DataFrame: A sorted DataFrame.
    """
    sorted_data = data.sort_values(by=sort_col, ascending=ascending).reset_index(drop=True)
    return sorted_data

def filter_by_condition(data: pd.DataFrame, filter_col: str, condition) -> pd.DataFrame:
    """
    Filters a DataFrame based on a condition applied to a specified column.

    Parameters:
    data (pd.DataFrame): The input DataFrame to filter.
    filter_col (str): The column name to apply the filter on.
    condition: A function or lambda that defines the filtering condition.

    Returns:
    pd.DataFrame: A filtered DataFrame.
    """
    filtered_data = data[data[filter_col].apply(condition)].reset_index(drop=True)
    return filtered_data