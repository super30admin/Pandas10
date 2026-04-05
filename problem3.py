"""
1. We need to find the data for each actor and director pair, so group by actor_id and director_id
2. We count the number of movies they have worked together
3. We only consider pairs who have worked together at least 3 times and return the actor_id and director_id
"""

import pandas as pd

def actors_and_directors(actor_director: pd.DataFrame) -> pd.DataFrame:
    cnts = actor_director.groupby(['actor_id', 'director_id']).size().reset_index(name='counts')
    return cnts[cnts['counts'] >= 3][['actor_id', 'director_id']]