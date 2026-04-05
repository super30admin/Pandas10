"""
1. We need to find the data for each date, so group by date_id
2. We need unique leads and unique partners for each date and make_name so we aggregate unique leads and unique partners
"""

import pandas as pd

def daily_leads_and_partners(daily_sales: pd.DataFrame) -> pd.DataFrame:
    return daily_sales.groupby(['date_id', 'make_name']).agg(unique_leads = ('lead_id', 'nunique'), unique_partners = ('partner_id', 'nunique')).reset_index()