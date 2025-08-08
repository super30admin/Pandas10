import pandas as pd

def categorize_products(activities: pd.DataFrame) -> pd.DataFrame:
    groups = activities.groupby('sell_date').agg(
        num_sold = ('product' , 'nunique'),
        products = ('product', lambda x : ','.join(sorted(set(x))))
    ).reset_index()
    return groups.sort_values(by = ['sell_date'])