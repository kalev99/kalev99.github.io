########################################################
# defaults.py
# Author: Caleb Baldwin
#
# Establish default values used in code
########################################################

# Coordinates
AUSTIN_COORDINATES = [30.2672, -97.7431]
AUSTIN_HUMANE_SOCIETY_COORDINATES = [30.3448, -97.7054]
AUSTIN_ANIMAL_SERVICES_COORDINATES = [30.2515, -97.68945]
TEXAS_ANIMAL_HEALTH_COMMISSION_COORDINATES = [30.3889, -97.7111]

# Strings
MARKER_HEADER = 'Animal Shelter'
MARKER_TEXT = 'Select an animal to view data.'
DASHBOARD_TITLE = 'Grazioso Salvare Animal Shelter - Dashboard'
DASHBOARD_AUTHOR = 'Author: Caleb Baldwin'
REQUIRED_NOTE = 'Asterisks (*) indicate required fields.'
MISSED_REQUIRED = 'You are missing required values. Please fill in all required fields.'

# Miscellaneous Values
EARTH_RADIUS_IN_KM = 6371

# Default Form Values
DEFAULT_FORM_VALUES = {
    '_id': "",
    'rec_num': 0,
    'animal_id': "",
    'name': "",
    'outcome_type': "",
    'outcome_subtype': "",
    'animal_type': "",
    'sex_upon_outcome': "",
    'age_upon_outcome': "",
    'breed': "",
    'color': "",
    'monthyear': "",
    'datetime': "",
    'date_of_birth': "",
    'location_lat': AUSTIN_COORDINATES[0],
    'location_long': AUSTIN_COORDINATES[1],
    'age_upon_outcome_in_weeks': 0
}