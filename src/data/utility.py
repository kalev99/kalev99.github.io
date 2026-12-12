########################################################
# utility.py
# Author: Caleb Baldwin
#
# Handles repetitive functionality
########################################################

# Imports
import pandas as pd

# Creates a new dataframe from the existing records in the database
# Primarily used to "refresh" the cached dataframe to align with reality
def create_dataframe(shelter):
    # Get all records from database
    df = pd.DataFrame.from_records(shelter.read({}))

    # Convert id to string to prevent errors
    if '_id' in df.columns:
        df['_id'] = df['_id'].astype(str)

    # Return new dataframe
    return df