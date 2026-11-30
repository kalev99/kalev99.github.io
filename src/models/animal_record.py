########################################################
# animal_record.py
# Author: Caleb Baldwin
#
# Structure defining a record in the database
########################################################

# Imports
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

# Animal Record struct
# Used only for storing and manipulating data without direct database interaction
class AnimalRecord(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: Optional[str] = Field(default=None, alias='_id')
    rec_num: Optional[int] = Field(default=0, alias='rec_num')
    animal_id: str = Field(alias='animal_id')
    name: Optional[str] = Field(default="", alias='name')
    outcome_type: Optional[str] = Field(default="", alias='outcome_type')
    outcome_subtype: Optional[str] = Field(default="", alias='outcome_subtype')
    animal_type: str = Field(alias='animal_type')
    sex_upon_outcome: Optional[str] = Field(default="", alias='sex_upon_outcome')
    age_upon_outcome: Optional[str] = Field(default="", alias='age_upon_outcome')
    breed: str = Field(alias='breed')
    color: Optional[str] = Field(default="", alias='color')
    monthyear: Optional[str] = Field(default="", alias='monthyear')
    date_time: Optional[str] = Field(default="", alias='datetime')
    date_of_birth: Optional[str] = Field(default="", alias='date_of_birth')
    location_lat: float = Field(alias='location_lat')
    location_long: float = Field(alias='location_long')
    age_upon_outcome_in_weeks: Optional[int] = Field(default=0, alias='age_upon_outcome_in_weeks')
