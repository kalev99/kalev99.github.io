########################################################
# dashboard_controller.py
# Author: Caleb Baldwin
#
# Handles callbacks and user interaction
########################################################

# Imports
import pandas as pd
import dash_leaflet as dl
from dash import html, Input, Output
from dash.exceptions import PreventUpdate

# Set all callbacks for user interactions
def set_callbacks(app):
    # Updates geo-location chart for selected row
    @app.callback(
        Output('map-id', "children"),
        [Input('animal_shelter_records', 'virtualRowData'),
        Input('animal_shelter_records', 'selectedRows')]
    )
    def update_map(view_data, selected_rows):
        # Verify data is valid; if not, use default
        if (view_data is None) or (selected_rows is None) or (len(selected_rows) != 1):
            # Initialize variables to default
            ### FIXME: Add hardcoded defaults to separate file
            marker_loc = [30.2672, -97.7431] 
            dynamic_popup = [
                html.H1('Animal Shelter'),
                html.P('Select an animal to view data.')
                ]
        else:
            # Get row data
            row = selected_rows[0]
            
            # Define marker location before render
            marker_loc = [row['location_lat'], row['location_long']]
            dynamic_popup = [
                html.H1(row['name']),
                html.P(row['breed'])
                ]
            
        # Returns map centered on marker
        return [
            dl.Map(style={'width': '1000px', 'height': '500px'},
                    center=marker_loc, zoom=10, children=[
                        dl.TileLayer(id="base-layer-id"),
                        # Creates marker
                        dl.Marker(position=marker_loc,
                                  children=[
                                      dl.Popup(dynamic_popup)
                                  ])
                    ])
        ]