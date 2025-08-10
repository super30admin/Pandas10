import pandas as pd

def categorize_products(activities: pd.DataFrame) -> pd.DataFrame:
    # return activities.groupby('sell_date')['product']\
    #                 .agg(['nunique', lambda x: ",".join(i for i in sorted(set(x)))]).reset_index()\
    #                 .rename(columns = {'nunique': 'num_sold', '<lambda_0>': 'products'})

    return activities.groupby('sell_date')\
                    .agg(num_sold = ('product', 'nunique'),
                         products = ('product', lambda x: ",".join(sorted(set(x))))).reset_index()
