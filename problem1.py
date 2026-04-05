"""
1. We need to find the data for each date, so group by sell_date
2. We need products sold on that day and comma separated names ordered lexicographically so we calculate number of unique products and list of products
3. Result needs to be sorted on sell_date
"""

import pandas as pd

def categorize_products(activities: pd.DataFrame) -> pd.DataFrame:

    df = activities.groupby('sell_date').agg(num_sold = ('product', 'nunique'), products=('product', lambda x: ','.join(sorted(x.unique())))).reset_index()
    df.sort_values('sell_date', inplace=True)
    return df