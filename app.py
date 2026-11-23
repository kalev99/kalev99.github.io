########################################################
# app.py
# Author: Caleb Baldwin
#
# MAIN, handles app and database and registers callbacks
########################################################

# Imports
import pandas as pd
from dash import Dash
from config import Config
from src.models.animal_shelter import AnimalShelter
from src.models.animal_ranker import AnimalRanker
from src.views.dashboard import create_layout
from src.controllers.dashboard_controller import set_callbacks

# Create Dash app
app = Dash(__name__)

# Initialize databse model using virtual environment
shelter = AnimalShelter(
    username = Config.MONGO_USER,
    password = Config.MONGO_PASS,
    host = Config.MONGO_HOST,
    port = Config.MONGO_PORT,
    db = Config.MONGO_DB,
    col = Config.MONGO_COL
)

# Get initial data from db
record_cache = shelter.read({})
df = pd.DataFrame.from_records(record_cache)
if '_id' in df.columns:
    df['_id'] = df['_id'].astype(str)

# Initialize view and controller
app.layout = create_layout(df)
set_callbacks(app, df)

# START APP
if __name__ == '__main__':
    app.run(debug=True, port=8050)