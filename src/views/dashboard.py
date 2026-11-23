########################################################
# dashboard.py
# Author: Caleb Baldwin
#
# Creates the visual components of the web application
########################################################

# Imports
from dash import dcc, html
import dash_ag_grid as dag
from src.data import defaults

# Define Columns
columnDefs = [
    { 'field': '_id', 'hide': True},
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
        id='animal_shelter_records',
        rowData=df.to_dict('records'),
        columnDefs=columnDefs,
        columnSize='sizeToFit',
        dashGridOptions={ 
            'pagination': True,
            'paginationPageSizeSelector': False,
            'paginationPageSize': 10,
            'rowSelection': 'single',
            'domLayout': 'autoHeight'
        },
        getRowStyle={
            'styleConditions': [
                {
                    'condition': 'node.isSelected()',
                    'style': {'backgroundColor': "#666666"}
                }
            ]
        }
    )

    return html.Div([
            ### Header ###
            html.Center(html.B(html.H1(defaults.DASHBOARD_TITLE))),
            html.Center(html.H2(defaults.DASHBOARD_AUTHOR)),
            html.Hr(),
            ### Filters ###
            html.Center(html.Div(
                [
                    dcc.Dropdown(
                        [
                            'Nearest to Austin Humane Society',
                            'Nearest to Austin Animal Services',
                            'Nearest to Texas Animal Health Commission'
                        ],
                        placeholder='No filter',
                        id='type_filter',
                        searchable=False,
                        style={'width': '100%', 'height': '100%'}
                    ),
                    dcc.Input(
                        id='max_record_filter',
                        placeholder='Enter max number of records (up to 500).',
                        type='number',
                        min=1,
                        max=500,
                        disabled=True,
                        debounce=True,
                        style={'width': '100%', 'height': '35px'}
                    ),
                    dcc.Button('Search', id='search_button', disabled=True,
                               style={'width': '50%', 'height': '35px', 'align-items': 'center'})
                ],
                style={
                    'display': 'flex',
                    'flexDirection': 'row',
                    'align-items': 'center',
                    'maxWidth': '1800px',
                    'gap': '10px',
                    'padding': '10px'
                }),
            ),
            ### Grid / Table ###
            html.Div([grid], style={'padding': '10px'}),
            html.Hr(),
            ### Buttons and Map ###
            html.Div([
                html.Div([
                    ### FIXME: No button functionality yet, adding in enhancement three
                    dcc.Button('Add New Animal', id='add_record', style={'width': '100%', 'padding': '10px'}),
                    dcc.Button('Edit Selected Record', id='edit_record', style={'width': '100%', 'padding': '10px'}),
                    dcc.Button('Delete Selected Record', id='delete_record', style={'width': '100%', 'padding': '10px'})
                ], style={
                    'display': 'flex', 
                    'flexDirection': 'column', 
                    'gap': '12px', 
                    'padding': '10px', 
                    'flex': '0 0 240px'
                }),
                html.Div(id='map-id', style={
                    'flex': '1 1 auto',
                    'minWidth': '500px', 
                    'height': '50vh',
                    'minHeight': '350px',
                    'maxHeight': '650px',
                    'padding': '10px'
                })
            ], style={
                'display': 'flex',
                'flexDirection': 'row',
                'gap': '20px',
                'maxWidth': '1800px',
                'margin': '0 auto',
                'padding': '0 10px'
            }),
            html.Hr()
    ])
