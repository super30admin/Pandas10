import pandas as pd

def actors_and_directors(actor_director: pd.DataFrame) -> pd.DataFrame:
    df = actor_director.groupby(['actor_id', 'director_id']).agg(coop = ('director_id', 'count')).reset_index()
    return df[df['coop'] >= 3].drop(columns = ['coop'])