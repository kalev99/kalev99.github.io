########################################################
# dashboard_controller.py
# Author: Caleb Baldwin
#
# Handles callbacks and user interaction
########################################################

# Imports
import dash_leaflet as dl
from dash import html, Input, Output, State
from dash.exceptions import PreventUpdate
from src.data import defaults
from src.models.animal_ranker import AnimalRanker

# Set all callbacks for user interactions
def set_callbacks(app, df):
    # Updates geo-location chart for selected row
    @app.callback(
        Output('map-id', 'children'),
        [Input('animal_shelter_records', 'virtualRowData'),
        Input('animal_shelter_records', 'selectedRows')]
    )
    def update_map(view_data, selected_rows):
        # Verify data is valid; if not, use default
        if (view_data is None) or (selected_rows is None) or (len(selected_rows) != 1):
            # Initialize variables to default
            marker_loc = defaults.AUSTIN_COORDINATES
            dynamic_popup = [
                html.H1(defaults.MARKER_HEADER),
                html.P(defaults.MARKER_TEXT)
                ]
        else:
            # Get row data
            row = selected_rows[0]
            
            # Define marker location before render
            marker_loc = [row['location_lat'], row['location_long']]
            dynamic_popup = [
                html.H1(row['name']),
                html.P(row['breed'] + " - " + row['animal_type'])
                ]
            
        # Returns map centered on marker
        return [
            dl.Map(style={'width': '100%', 'height': '100%'},
                    center=marker_loc, zoom=11, children=[
                        dl.TileLayer(id="base-layer-id"),
                        # Creates marker
                        dl.Marker(position=marker_loc,
                                  children=[
                                      dl.Popup(dynamic_popup)
                                  ])
                    ])
        ]

    # Enables input if filter is selected
    @app.callback(
        Output('max_record_filter', 'disabled'),
        Input('type_filter', 'value')
    )
    def enable_filter(value):
        if value != None:
            return False
        else:
            return True

    # Enables search button if filter is selected
    @app.callback(
        Output('search_button', 'disabled'),
        Input('max_record_filter', 'value')
    )
    def enable_search(value):
        # Skip update if value is not set
        if value is None:
            raise PreventUpdate
        elif (value >= 1) and (value <= 500):
            return False
        else:
            return True

    # Update rowData in AgGrid with filter records
    @app.callback(
        Output('animal_shelter_records', 'rowData'),
        Input('search_button', 'n_clicks'),
        State('type_filter', 'value'),
        State('max_record_filter', 'value')
    )
    def update_data(n_clicks, location, max_num_records):
        # Skip update if values are not valid
        if (not n_clicks) or (location is None) or (max_num_records is None) or (max_num_records <= 0):
            raise PreventUpdate

        # Determine which coordinates to use for calculations
        target_loc = []
        match location:
            case 'Nearest to Austin Humane Society':
                target_loc = defaults.AUSTIN_HUMANE_SOCIETY_COORDINATES
            case 'Nearest to Austin Animal Services':
                target_loc = defaults.AUSTIN_ANIMAL_SERVICES_COORDINATES
            case 'Nearest to Texas Animal Health Commission':
                target_loc = defaults.TEXAS_ANIMAL_HEALTH_COMMISSION_COORDINATES
            case _:
                target_loc = defaults.AUSTIN_COORDINATES

        # Animal Ranker returns a dataframe of the closest animals
        return AnimalRanker.find_closest_animals(df, target_loc[0], target_loc[1], max_num_records)
        

        