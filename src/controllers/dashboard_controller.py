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
from src.data.utility import create_dataframe
from src.models.animal_record import AnimalRecord

# Set all callbacks for user interactions
def set_callbacks(app, df, shelter):
    # On selecting a row in the table
    # Updates geo-location map for selected row
    @app.callback(
        Output('map-id', 'children'),
        Input('animal_shelter_records', 'selectedRows'),
        State('animal_shelter_records', 'virtualRowData'),
        prevent_initial_call=True
    )
    def update_map(selected_rows, view_data):
        # Verify data is valid; if not, use default
        if (view_data is None) or (selected_rows is None) or (len(selected_rows) != 1):
            # Set marker location to Austin TX city center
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

    # Filter Dropdown Callback
    # Enables input for max number of files
    @app.callback(
        Output('max_record_filter', 'disabled'),
        Input('type_filter', 'value'),
        prevent_initial_call=True
    )
    def enable_filter(filter):
        # If a filter is selected, enable number of records input
        if filter != None:
            return False
        else:
            return True

    # Max Records Input Callback
    # Enables search button if max num filter input received
    @app.callback(
        Output('search_button', 'disabled'),
        Input('max_record_filter', 'value'),
        State('type_filter', 'value'),
        prevent_initial_call=True
    )
    def enable_search(num_records, filter):
        # If a valid number is input, enable search
        if ((num_records >= 1) and (num_records <= 500)) or (filter is None):
            return False
        else:
            return True

    # Search Button Callback
    # Update rowData in AgGrid with filter records
    @app.callback(
        Output('animal_shelter_records', 'rowData'),
        Input('search_button', 'n_clicks'),
        State('type_filter', 'value'),
        State('max_record_filter', 'value'),
        prevent_initial_call=True
    )
    def update_data(n_clicks, filter, max_num_records):
        # Skip update if values are not valid
        if (not n_clicks) or (max_num_records is None) or (max_num_records <= 0):
            raise PreventUpdate

        # If no filter is selected on search, reset ag grid
        if filter is None:
            return df.to_dict('records')

        # Determine which coordinates to use for calculations
        # based on selected filter
        target_loc = []
        match filter:
            case 'Nearest to Austin Humane Society':
                target_loc = defaults.AUSTIN_HUMANE_SOCIETY_COORDINATES
            case 'Nearest to Austin Animal Services':
                target_loc = defaults.AUSTIN_ANIMAL_SERVICES_COORDINATES
            case 'Nearest to Texas Animal Health Commission':
                target_loc = defaults.TEXAS_ANIMAL_HEALTH_COMMISSION_COORDINATES
            case _:
                target_loc = defaults.AUSTIN_COORDINATES

        # Returns a dataframe of the closest animals
        return AnimalRanker.find_closest_animals(df, target_loc[0], target_loc[1], max_num_records)

    # Add Button Callback
    # Shows new blank form when add record button is clicked
    @app.callback(
        Output('main_div', 'style'),
        Output('form_div', 'style'),
        Output('_id-input', 'value'),
        Output('rec_num-input', 'value'),
        Output('animal_id-input', 'value'),
        Output('name-input', 'value'),
        Output('outcome_type-input', 'value'),
        Output('outcome_subtype-input', 'value'),
        Output('animal_type-input', 'value'),
        Output('sex_upon_outcome-input', 'value'),
        Output('age_upon_outcome-input', 'value'),
        Output('breed-input', 'value'),
        Output('color-input', 'value'),
        Output('monthyear-input', 'value'),
        Output('datetime-input', 'value'),
        Output('date_of_birth-input', 'value'),
        Output('location_lat-input', 'value'),
        Output('location_long-input', 'value'),
        Output('age_upon_outcome_in_weeks-input', 'value'),
        Input('add_record', 'n_clicks'),
        prevent_initial_call=True
    )
    def open_new_form(n_clicks):
        # Skip update if button has not been clicked or does not exist
        if (not n_clicks):
            raise PreventUpdate

        # Set row to blank or default values
        row = defaults.DEFAULT_FORM_VALUES
        
        # Hide main screen and show form
        return ({'display': 'none'}, {'display': 'flex'}, row['_id'], row['rec_num'],
                row['animal_id'], row['name'], row['outcome_type'], row['outcome_subtype'], 
                row['animal_type'],row ['sex_upon_outcome'], row['age_upon_outcome'], row['breed'],
                row['color'], row['monthyear'], row['datetime'], row['date_of_birth'],
                row['location_lat'], row['location_long'], row['age_upon_outcome_in_weeks'])

    # Edit Button Callback
    # Collects data from the currently selected row and creates a form from it
    @app.callback(
        Output('main_div', 'style', allow_duplicate=True),
        Output('form_div', 'style', allow_duplicate=True),
        Output('_id-input', 'value', allow_duplicate=True),
        Output('rec_num-input', 'value', allow_duplicate=True),
        Output('animal_id-input', 'value', allow_duplicate=True),
        Output('name-input', 'value', allow_duplicate=True),
        Output('outcome_type-input', 'value', allow_duplicate=True),
        Output('outcome_subtype-input', 'value', allow_duplicate=True),
        Output('animal_type-input', 'value', allow_duplicate=True),
        Output('sex_upon_outcome-input', 'value', allow_duplicate=True),
        Output('age_upon_outcome-input', 'value', allow_duplicate=True),
        Output('breed-input', 'value', allow_duplicate=True),
        Output('color-input', 'value', allow_duplicate=True),
        Output('monthyear-input', 'value', allow_duplicate=True),
        Output('datetime-input', 'value', allow_duplicate=True),
        Output('date_of_birth-input', 'value', allow_duplicate=True),
        Output('location_lat-input', 'value', allow_duplicate=True),
        Output('location_long-input', 'value', allow_duplicate=True),
        Output('age_upon_outcome_in_weeks-input', 'value', allow_duplicate=True),
        Input('edit_record', 'n_clicks'),
        State('animal_shelter_records', 'virtualRowData'),
        State('animal_shelter_records', 'selectedRows'),
        prevent_initial_call=True
    )
    def open_existing_form(n_clicks, view_data, selected_rows):
        # Skip update if any data is invalid
        if (not n_clicks) or (view_data is None) or (selected_rows is None) or (len(selected_rows) != 1):
            raise PreventUpdate
        else:
            # Get row data
            row = selected_rows[0]

        # Hide main screen and show form with collected information
        return ({'display': 'none'}, {'display': 'flex'}, row['_id'], row['rec_num'],
                row['animal_id'], row['name'], row['outcome_type'], row['outcome_subtype'], 
                row['animal_type'],row ['sex_upon_outcome'], row['age_upon_outcome'], row['breed'],
                row['color'], row['monthyear'], row['datetime'], row['date_of_birth'],
                row['location_lat'], row['location_long'], row['age_upon_outcome_in_weeks'])

    # Delete Button Callback
    # Removes the currently selected update from the dataframe and updates table
    @app.callback(
        Output('animal_shelter_records', 'rowData', allow_duplicate=True),
        Input('delete_record', 'n_clicks'),
        State('animal_shelter_records', 'selectedRows'),
        prevent_initial_call=True
    )
    def delete_record(n_clicks,selected_rows):
        # Skip update if any data is invalid
        if (not n_clicks) or (selected_rows is None) or (len(selected_rows) != 1):
            raise PreventUpdate
        
        # Get row data
        row = selected_rows[0]

        # Delete the row from the database
        # If a row was deleted, reset viewdata
        if (shelter.delete(row['_id']) > 0):
            new_df = create_dataframe(shelter)
            return new_df.to_dict('records')

        # Stop update if no match in shelter
        # Should be impossible, prints alert if reached
        print("Deleted record is not in the database!")
        raise PreventUpdate

    # Cancel Button Callback
    # Returns to the main screen without submitting the form
    @app.callback(
        Output('main_div', 'style', allow_duplicate=True),
        Output('form_div', 'style', allow_duplicate=True),
        Output('required_text', 'style', allow_duplicate=True),
        Input('cancel_form', 'n_clicks'),
        prevent_initial_call=True
    )
    def cancel_form(n_clicks):
        # Skip update if not clicked
        if n_clicks is None:
            PreventUpdate

        # Shows main screen and hides form
        return {'display': 'block'}, {'display': 'none'}, {'display': 'none'}

    # Submit Button Callback
    # Adds or updates record based on ID, then returns to main screen
    @app.callback(
        Output('main_div', 'style', allow_duplicate=True),
        Output('form_div', 'style', allow_duplicate=True),
        Output('required_text', 'style', allow_duplicate=True),
        Output('animal_shelter_records', 'rowData', allow_duplicate=True),
        Input('submit_form', 'n_clicks'),
        State('_id-input', 'value'),
        State('rec_num-input', 'value'),
        State('animal_id-input', 'value'),
        State('name-input', 'value'),
        State('outcome_type-input', 'value'),
        State('outcome_subtype-input', 'value'),
        State('animal_type-input', 'value'),
        State('sex_upon_outcome-input', 'value'),
        State('age_upon_outcome-input', 'value'),
        State('breed-input', 'value'),
        State('color-input', 'value'),
        State('monthyear-input', 'value'),
        State('datetime-input', 'value'),
        State('date_of_birth-input', 'value'),
        State('location_lat-input', 'value'),
        State('location_long-input', 'value'),
        State('age_upon_outcome_in_weeks-input', 'value'),
        prevent_initial_call=True
    )
    def submit_form(n_clicks, id, rec_num, animal_id, name, outcome_type, outcome_subtype, animal_type,
                    sex_upon_outcome, age_upon_outcome, breed, color, monthyear, datetime, date_of_birth,
                    location_lat, location_long, age_upon_outcome_in_weeks):
        # Skip update if not clicked
        if n_clicks is None:
            PreventUpdate

        # If any required fields are not complete, skip update
        if None in (animal_id, animal_type, breed, location_lat, location_long):
            PreventUpdate

        # Create new animal record
        new_animal = AnimalRecord(
            id=id,
            rec_num=rec_num,
            animal_id=animal_id,
            name=name,
            outcome_type=outcome_type,
            outcome_subtype=outcome_subtype,
            animal_type=animal_type,
            sex_upon_outcome=sex_upon_outcome,
            age_upon_outcome=age_upon_outcome,
            breed=breed,
            color=color,
            monthyear=monthyear,
            datetime=datetime,
            date_of_birth=date_of_birth,
            location_lat=location_lat,
            location_long=location_long,
            age_upon_outcome_in_weeks=age_upon_outcome_in_weeks
        )

        # If there is no id, insert new record
        if (new_animal.id == ""):
            # Override id to ensure automatic generation
            new_animal.id = None

            # If insert fails, skip update
            if (shelter.create(new_animal) == ""):
                PreventUpdate

            # Otherwise, create updated dataframe and return to main screen
            new_df = create_dataframe(shelter)
            return {'display': 'block'}, {'display': 'none'}, {'display': 'none'}, new_df.to_dict('records')
        
        # If id already exists, attempt to update existing record
        else:
            # If insert fails, skip update
            if (shelter.update(new_animal) == 0):
                PreventUpdate

            #Otherwise, create updated dataframe and return to main screen
            new_df = create_dataframe(shelter)
            return {'display': 'block'}, {'display': 'none'}, {'display': 'none'}, new_df.to_dict('records')