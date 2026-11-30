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
from src.views.dashboard import create_layout
from src.controllers.dashboard_controller import set_callbacks
from src.data.utility import create_dataframe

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

# Layout refresh
def serve_layout():
    df = create_dataframe(shelter)
    return create_layout(df)

### App Initialization ###
app.layout = serve_layout
df = create_dataframe(shelter)
set_callbacks(app, df, shelter)

# START APP
if __name__ == '__main__':
    app.run(debug=True, port=8050)