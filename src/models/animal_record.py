########################################################
# animal_record.py
# Author: Caleb Baldwin
#
# Structure defining a record in the database
########################################################

# Imports
from pydantic import BaseModel, Field
from datetime import datetime

# Animal Record struct
# Used only for storing and manipulating data without direct database interaction
class AnimalRecord(BaseModel):
    id: str = Field(alias='_id')
    rec_num: int = Field(alias='rec_num')
    animal_id: str = Field(alias='animal_id')
    name: str = Field(alias='name')
    outcome_type: str = Field(alias='outcome_type')
    outcome_subtype: str = Field(alias='outcome_subtype')
    animal_type: str = Field(alias='animal_type')
    sex_upon_outcome: str = Field(alias='sex_upon_outcome')
    age_upon_outcome: str = Field(alias='age_upon_outcome')
    breed: str = Field(alias='breed')
    color: str = Field(alias='color')
    monthyear: str = Field(alias='monthyear')
    date_time: datetime = Field(alias='datetime')
    date_of_birth: str = Field(alias='date_of_birth')
    location_lat: float = Field(alias='location_lat')
    location_long: float = Field(alias='location_long')
    age_upon_outcome_in_weeks: int = Field(alias='age_upon_outcome_in_weeks')

    
    