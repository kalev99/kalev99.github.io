########################################################
# utility.py
# Author: Caleb Baldwin
#
# Handles repetitive functionality
########################################################

# Imports
import pandas as pd

def create_dataframe(shelter):
    df = pd.DataFrame.from_records(shelter.read({}))
    if '_id' in df.columns:
        df['_id'] = df['_id'].astype(str)
    return df