import dash
from dash import dcc, html, dash_table
import pandas as pd
import plotly.express as px
from dash.dependencies import Input, Output, State

# Initialize the Dash app
app = dash.Dash(__name__)
app.title = "Enhanced Attendance Dashboard"

# Function to read and process data
def read_and_process_data():
    try:
        # Load the CSV file
        df = pd.read_csv('student.csv')

        # Process the data
        df['Absent'] = df['Absent'].str.strip()  # Remove extra spaces

        # Calculate attendance metrics
        attendance = df.groupby('Name')['Absent'].value_counts().unstack(fill_value=0)
        attendance['Total Scans'] = attendance.sum(axis=1)
        attendance['Present Count'] = attendance.get('Present', 0)
        attendance['Absent Count'] = attendance.get('Absent', 0)
        attendance['Attendance Percentage'] = (attendance['Present Count'] / attendance['Total Scans']) * 100

        # Add eligibility categories
        def determine_eligibility(percentage):
            if percentage > 85:
                return "Eligible"
            elif 75 <= percentage <= 85:
                return "Needs Certificate"
            else:
                return "Not Eligible"

        attendance['Eligibility'] = attendance['Attendance Percentage'].apply(determine_eligibility)
        attendance.reset_index(inplace=True)  # Reset index to make 'Name' a column

        return attendance

    except Exception as e:
        print(f"Error reading data: {e}")
        return pd.DataFrame()

# Read the data
df_attendance = read_and_process_data()

# App Layout
app.layout = html.Div(style={'backgroundColor': '#2C3E50', 'padding': '20px'}, children=[
    html.H1("Enhanced Student Attendance Dashboard", style={
        "textAlign": "center",
        "color": "#F39C12",
        "fontFamily": "Arial, sans-serif"
    }),

    # Eligibility criteria message
    html.Div(
        id="eligibility-message",
        style={
            "padding": "15px",
            "marginTop": "20px",
            "fontWeight": "bold",
            "textAlign": "center",
            "fontSize": "18px",
            "border": "2px solid #34495E",
            "borderRadius": "10px",
        },
        children=[
            html.P("Eligibility Criteria:", style={"color": "#F39C12"}),
            html.Ul([
                html.Li("Above 85%: Directly Eligible", style={"color": "#27AE60"}),
                html.Li("Between 75% - 85%: Eligible with Medical/Sports Certificate", style={"color": "#F1C40F"}),
                html.Li("Below 75%: Not Eligible for Exams", style={"color": "#E74C3C"}),
            ])
        ]
    ),

    # Table for attendance data
    dash_table.DataTable(
        id='attendance-table',
        columns=[
            {'name': 'Name', 'id': 'Name'},
            {'name': 'Present Count', 'id': 'Present Count'},
            {'name': 'Absent Count', 'id': 'Absent Count'},
            {'name': 'Total Scans', 'id': 'Total Scans'},
            {'name': 'Attendance Percentage', 'id': 'Attendance Percentage'},
            {'name': 'Eligibility', 'id': 'Eligibility'}
        ],
        data=df_attendance.to_dict('records'),
        style_table={'height': '300px', 'overflowY': 'auto'},
        style_cell={'textAlign': 'center', 'padding': '10px', 'fontFamily': 'Arial, sans-serif'},
        style_data_conditional=[
            {
                'if': {'filter_query': '{Eligibility} = "Not Eligible"'},
                'backgroundColor': '#E74C3C',
                'color': '#FFFFFF',
            },
            {
                'if': {'filter_query': '{Eligibility} = "Eligible"'},
                'backgroundColor': '#27AE60',
                'color': '#FFFFFF',
            },
            {
                'if': {'filter_query': '{Eligibility} = "Needs Certificate"'},
                'backgroundColor': '#F1C40F',
                'color': '#2C3E50',
            },
        ],
    ),

    # Interactive bar chart
    dcc.Graph(
        id='attendance-bar-chart',
        figure=px.bar(df_attendance, x='Name', y='Attendance Percentage', color='Eligibility',
                      title='Attendance Percentage by Student',
                      labels={'Attendance Percentage': 'Percentage of Attendance'},
                      barmode='group',
                      color_discrete_map={
                          'Eligible': '#27AE60',
                          'Needs Certificate': '#F1C40F',
                          'Not Eligible': '#E74C3C'
                      }).update_layout(
            showlegend=True,
            plot_bgcolor='#2C3E50',
            paper_bgcolor='#2C3E50',
            font=dict(color='#FFFFFF')
        )
    ),

    # Pie chart for eligibility distribution
    dcc.Graph(
        id='eligibility-pie-chart',
        figure=px.pie(df_attendance, names='Eligibility', title='Eligibility Distribution',
                      color='Eligibility',
                      color_discrete_map={
                          'Eligible': '#27AE60',
                          'Needs Certificate': '#F1C40F',
                          'Not Eligible': '#E74C3C'
                      },
                      hole=0.3).update_traces(
            textinfo='percent+label',
            marker=dict(colors=['#27AE60', '#F1C40F', '#E74C3C']),
            textfont=dict(color='white')
        ).update_layout(
            plot_bgcolor='#2C3E50',
            paper_bgcolor='#2C3E50',
            font=dict(color='#FFFFFF')
        )
    ),

    # Leaderboard (Top 5 performers)
    html.Div(
        style={'marginTop': '20px'},
        children=[
            html.H2("Top 5 Performers", style={"color": "#F39C12", "textAlign": "center"}),
            dcc.Graph(
                id='leaderboard',
                figure=px.bar(
                    df_attendance.nlargest(5, 'Attendance Percentage'),
                    x='Name',
                    y='Attendance Percentage',
                    text='Attendance Percentage',
                    title='Top 5 Attendance Performers',
                    labels={'Attendance Percentage': 'Percentage'},
                    color='Attendance Percentage',
                    color_continuous_scale='Greens'
                ).update_traces(
                    texttemplate='%{text:.2f}%',
                    textposition='outside'
                ).update_layout(
                    showlegend=False,
                    plot_bgcolor='#2C3E50',
                    paper_bgcolor='#2C3E50',
                    font=dict(color='#FFFFFF')
                )
            )
        ]
    ),
])

# Callback to update dashboard
@app.callback(
    Output('attendance-table', 'data'),
    Output('attendance-bar-chart', 'figure'),
    Output('eligibility-pie-chart', 'figure'),
    Input('attendance-table', 'data')
)
def update_dashboard(input_data):
    df_attendance = read_and_process_data()

    # Update table data
    table_data = df_attendance.to_dict('records')

    # Updated bar chart
    bar_chart = px.bar(df_attendance, x='Name', y='Attendance Percentage', color='Eligibility',
                       title='Attendance Percentage by Student',
                       labels={'Attendance Percentage': 'Percentage of Attendance'},
                       barmode='group',
                       color_discrete_map={
                           'Eligible': '#27AE60',
                           'Needs Certificate': '#F1C40F',
                           'Not Eligible': '#E74C3C'
                       }).update_layout(
        showlegend=True,
        plot_bgcolor='#2C3E50',
        paper_bgcolor='#2C3E50',
        font=dict(color='#FFFFFF')
    )

    # Updated pie chart
    pie_chart = px.pie(df_attendance, names='Eligibility', title='Eligibility Distribution',
                       color='Eligibility',
                       color_discrete_map={
                           'Eligible': '#27AE60',
                           'Needs Certificate': '#F1C40F',
                           'Not Eligible': '#E74C3C'
                       },
                       hole=0.3).update_traces(
        textinfo='percent+label',
        marker=dict(colors=['#27AE60', '#F1C40F', '#E74C3C']),
        textfont=dict(color='white')
    ).update_layout(
        plot_bgcolor='#2C3E50',
        paper_bgcolor='#2C3E50',
        font=dict(color='#FFFFFF')
    )

    return table_data, bar_chart, pie_chart


# Run the app
if __name__ == '__main__':
    app.run_server(debug=True)
