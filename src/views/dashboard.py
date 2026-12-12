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
    { 'field': 'name', 'headerName': 'Name'},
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
        # Highlight a row when it is selected
        getRowStyle={
            'styleConditions': [
                {
                    'condition': 'node.isSelected()',
                    'style': {'backgroundColor': "#666666"}
                }
            ]
        }
    )

    # Form layout for adding or editing new records
    form = html.Form( 
        id='animal_form',
        children=[
            html.Div([html.Button('Cancel', id='cancel_form', type='button', className='btn')]),
            html.Div([html.H2(defaults.REQUIRED_NOTE)]),
            html.Div([html.Label("Database ID (Automatic)"), dcc.Input(id='_id-input', type='text', disabled=True, className='inp')]),
            html.Div([html.Label("Record Number (Automatic)"), dcc.Input(id='rec_num-input', type='number', disabled=True, className='inp')]),
            html.Div([html.Label("Animal ID*"), dcc.Input(id='animal_id-input', type='text', className='inp')]),
            html.Div([html.Label("Animal Name"), dcc.Input(id='name-input', type='text', className='inp')]),
            html.Div([html.Label("Outcome Type"), dcc.Input(id='outcome_type-input', type='text', className='inp')]),
            html.Div([html.Label("Outcome Subtype"), dcc.Input(id='outcome_subtype-input', type='text', className='inp')]),
            html.Div([html.Label("Animal Type*"), dcc.Input(id='animal_type-input', type='text', className='inp')]),
            html.Div([html.Label("Sex Upon Outcome"), dcc.Input(id='sex_upon_outcome-input', type='text', className='inp')]),
            html.Div([html.Label("Age Upon Outcome"), dcc.Input(id='age_upon_outcome-input', type='text', className='inp')]),
            html.Div([html.Label("Breed*"), dcc.Input(id='breed-input', type='text', className='inp')]),
            html.Div([html.Label("Color"), dcc.Input(id='color-input', type='text', className='inp')]),
            html.Div([html.Label("Date of Outcome"), dcc.Input(id='monthyear-input', type='text', className='inp')]),
            html.Div([html.Label("Time of Outcome*"),dcc.Input(id='datetime-input', type='text', className='inp')]),
            html.Div([html.Label("Date of Birth*"), dcc.Input(id='date_of_birth-input', type='text', className='inp')]),
            html.Div([html.Label("Latitude*"), dcc.Input(id='location_lat-input', type='number', className='inp')]),
            html.Div([html.Label("Longitude*"), dcc.Input(id='location_long-input', type='number', className='inp')]),
            html.Div([html.Label("Age in Weeks"), dcc.Input(id='age_upon_outcome_in_weeks-input', type='number', className='inp')]),
            html.Div([html.H1(defaults.MISSED_REQUIRED)], id='required_text', style={'display': 'none', 'color': 'red'}),
            html.Div([html.Button('Submit', id='submit_form', type='button', className='btn')])
        ]
    )

    # Creates layout
    return html.Div([
            ### Header ###
            html.Center(html.B(html.H1(defaults.DASHBOARD_TITLE))),
            html.Center(html.H2(defaults.DASHBOARD_AUTHOR)),
            html.Hr(),
            ### Main Page ###
            html.Div([
                ### Filters ###
                html.Center(
                    html.Div(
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
                                className='dropdown',
                                style={'width': '100%'}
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
                            html.Button('Search', id='search_button', disabled=True, className='btn',
                                       style={'width': '50%', 'height': '35px'})
                        ],
                        style={
                            'display': 'flex',
                            'flexDirection': 'row',
                            'align-items': 'center',
                            'maxWidth': '1800px',
                            'gap': '10px',
                            'padding': '10px'
                        }
                    )
                ),
                ### Grid / Table ###
                html.Div([grid], style={'padding': '10px'}),
                html.Hr(),
                ### Buttons and Map ###
                html.Div([
                    html.Div(
                        [
                            html.Button('Add New Animal', id='add_record', className='btn', style={'width': '100%'}),
                            html.Button('Edit Selected Record', id='edit_record', className='btn', style={'width': '100%'}),
                            html.Button('Delete Selected Record', id='delete_record', className='btn', style={'width': '100%'})
                        ],
                        style={
                            'display': 'flex',
                            'flexDirection': 'column',
                            'gap': '12px',
                            'padding': '10px', 
                            'flex': '50%'
                        }
                    ),
                    html.Div(id='map-id', style={
                        'flex': '100%',
                        'minWidth': '500px',
                        'height': '50vh',
                        'minHeight': '350px',
                        'maxHeight': '650px',
                        'padding': '10px'
                        }
                    )
                ], style={
                    'display': 'flex',
                    'flexDirection': 'row',
                    'gap': '20px',
                    'maxWidth': '1800px',
                    'margin': '0 auto',
                    'padding': '0 10px'
                    }
                ),
            ], id='main_div'),
            html.Hr(),
            ### Form (Hidden by default) ###
            html.Div(
                [form],
                id='form_div', 
                style={'padding': '10px', 'display': 'none', 'maxWidth': '500px', 'align-items': 'center'}
            )
    ])
