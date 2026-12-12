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
        # Convert all measurements to radians
        lat1 = np.radians(target_lat)
        long1 = np.radians(target_long)
        lat2 = np.radians(df['location_lat'].to_numpy())
        long2 = np.radians(df['location_long'].to_numpy())

        # Get distance between points
        lat_dist = lat2 - lat1
        long_dist = long2 - long1

        # Haversine formula to calculate distance accounting for Earth's curvature
        array = np.sin(lat_dist / 2.0)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(long_dist / 2.0)**2 
        dist_array = defaults.EARTH_RADIUS_IN_KM * 2 * np.arcsin(np.sqrt(array))

        # Assigns measured distances to database, then takes X smallest distances
        closest_df = df.assign(distance=dist_array).nsmallest(max_results, 'distance')

        # Returns the X records with the smallest distances
        return closest_df.to_dict('records')