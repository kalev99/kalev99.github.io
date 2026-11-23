########################################################
# animal_ranker.py
# Author: Caleb Baldwin
#
# Handles filtering the closest animals
########################################################

# Imports
import numpy as np
import pandas as pd
from src.data import defaults

# Animal Ranker class
# Links to provided data frame for search and filter
class AnimalRanker:
    # Locates X closest animals to given coordinates
    @staticmethod
    def find_closest_animals(df: pd.DataFrame, target_lat, target_long, max_results):
        # Convert all measurements to radians for Haversine formula
        lat1 = np.radians(target_lat)
        long1 = np.radians(target_long)
        lat2 = np.radians(df['location_lat'].to_numpy())
        long2 = np.radians(df['location_long'].to_numpy())

        # Calculate distances for all records using Haversine formula
        lat_dist = lat2 - lat1
        long_dist = long2 - long1
        array = np.sin(lat_dist / 2.0)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(long_dist / 2.0)**2 
        dist_array = defaults.EARTH_RADIUS_IN_KM * 2 * np.arcsin(np.sqrt(array))

        # Return X records with the smallest calculated distances
        closest_df = df.assign(distance=dist_array).nsmallest(max_results, 'distance')
        return closest_df.to_dict('records')