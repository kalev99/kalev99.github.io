########################################################
# dashboard.py
# Author: Caleb Baldwin
#
# Creates the visual components of the web application
########################################################

# Imports
from dash import dcc, html
import dash_ag_grid as dag

# Define Columns
columnDefs = [
    { 'field': 'rec_num', 'headerName': 'Record Number' },
    { 'field': 'animal_id', 'headerName': 'ID' },
    { 'field': 'name'},
    { 'field': 'outcome_type', 'headerName': 'Outcome' },
    { 'field': 'outcome_subtype', 'headerName': 'Outcome Reason' },
    { 'field': 'animal_type', 'headerName': 'Animal Type' },
    { 'field': 'sex_upon_outcome', 'headerName': 'Sex Upon Outcome' },
    { 'field': 'age_upon_outcome', 'headerName': 'Age Upon Outcome', 'sortable': False },
    { 'field': 'breed', 'headerName': 'Breed' },
    { 'field': 'color', 'headerName': 'Color', 'sortable': False },
    { 'field': 'monthyear', 'headerName': 'Date of Outcome', 'sortable': False },
    { 'field': 'datetime', 'headerName': 'Time of Outcome', 'sortable': False },
    { 'field': 'date_of_birth', 'headerName': 'Birth Date' },
    { 'field': 'location_lat', 'headerName': 'Latitude', 'sortable': False },
    { 'field': 'location_long', 'headerName': 'Longitude', 'sortable': False },
    { 'field': 'age_upon_outcome_in_weeks', 'headerName': 'Age in Weeks' }
]

# Dashboard layout
def create_layout(df):
    # Define the table and set customizations
    grid = dag.AgGrid(
        id = 'animal_shelter_records',
        rowData = df.to_dict('records'),
        columnDefs = columnDefs,
        columnSize = 'sizeToFit',
        dashGridOptions = { 
            'pagination': True,
            'paginationPageSizeSelector': False,
            'paginationPageSize': 10,
            'rowSelection': 'single',
            'domLayout': 'autoHeight'
        },
        getRowStyle = {
            'styleConditions': [
                {
                    'condition': 'node.isSelected()',
                    'style': {'backgroundColor': "#666666"}
                }
            ]
        }
    )

    return html.Div([
            html.Div(id='hidden-div', style={'display':'none'}),
            html.Center(html.B(html.H1('Grazioso Salvare Animal Shelter - Dashboard'))),
            html.Center(html.H2('Author: Caleb Baldwin')),
            html.Hr(),
            html.Div([grid], style={'minWidth': 0}),
            html.Center(html.Div(id='map-id', style={'minWidth': 0})),
            html.Hr()
    ])
