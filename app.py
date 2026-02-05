# Real Estate Dashboard - Price Trends
# TODO: maybe add more features later?

import dash
from dash import dcc, html, Input, Output, State
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime
import os

# my custom modules
from data_processing import DataProcessor
from config import *

# setup dash app
app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    title=DASHBOARD_TITLE,
    suppress_callback_exceptions=True
)

server = app.server  # for deployment stuff

def load_dashboard_data():
    # load the data and process it
    try:
        if os.path.exists(DATA_PATH):
            processor = DataProcessor(DATA_PATH)
            processor.load_data()
            processor.clean_data()
            # aggregate by month
            processed_df = processor.aggregate_data(freq='M', agg_func='mean')
            metrics_df = processor.calculate_growth_metrics()
            return processor.df, processed_df, metrics_df
        else:
            return pd.DataFrame(), pd.DataFrame(), pd.DataFrame()
    except Exception as e:
        print(f"Error loading data: {str(e)}")
        # return empty frames if something breaks
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame()

raw_data, processed_data, growth_metrics = load_dashboard_data()

def create_header():
    # header section
    return dbc.Container([
        dbc.Row([
            dbc.Col([
                html.H1(DASHBOARD_TITLE, className="text-primary mb-2"),
                html.P(
                    "Explore real estate price trends, compare regions, and discover growth opportunities",
                    className="lead text-muted"
                )
            ], width=12)
        ]),
        html.Hr()
    ], fluid=True, className="py-3")


def create_filters():
    # filter controls for the dashboard
    if processed_data.empty:
        return html.Div("No data available. Please add data to the 'data' folder.", 
                       className="alert alert-warning")
    
    regions = sorted(processed_data['region'].unique())
    min_date = processed_data['date'].min()
    max_date = processed_data['date'].max()
    
    return dbc.Card([
        dbc.CardBody([
            dbc.Row([
                dbc.Col([
                    html.Label("Select Regions:", className="fw-bold"),
                    dcc.Dropdown(
                        id='region-filter',
                        options=[{'label': 'All Regions', 'value': 'all'}] + 
                                [{'label': region, 'value': region} for region in regions],
                        value='all',
                        multi=True,
                        placeholder="Select regions..."
                    )
                ], md=6),
                dbc.Col([
                    html.Label("Date Range:", className="fw-bold"),
                    dcc.DatePickerRange(
                        id='date-filter',
                        min_date_allowed=min_date,
                        max_date_allowed=max_date,
                        start_date=min_date,
                        end_date=max_date,
                        display_format='MMM YYYY'
                    )
                ], md=6)
            ]),
            dbc.Row([
                dbc.Col([
                    html.Label("Aggregation Method:", className="fw-bold mt-3"),
                    dcc.RadioItems(
                        id='agg-method',
                        options=[
                            {'label': ' Average Price', 'value': 'mean'},
                            {'label': ' Median Price', 'value': 'median'}
                        ],
                        value='mean',
                        inline=True,
                        className="ms-2"
                    )
                ], md=6),
                dbc.Col([
                    html.Label("Chart Type:", className="fw-bold mt-3"),
                    dcc.RadioItems(
                        id='chart-type',
                        options=[
                            {'label': ' Line Chart', 'value': 'line'},
                            {'label': ' Area Chart', 'value': 'area'}
                        ],
                        value='line',
                        inline=True,
                        className="ms-2"
                    )
                ], md=6)
            ])
        ])
    ], className="mb-4 shadow-sm")


def create_kpi_cards():
    if growth_metrics.empty:
        return html.Div()
    
    # get top region
    top_growth_region = growth_metrics.iloc[0]
    avg_growth = growth_metrics['total_growth_pct'].mean()
    # count how many regions are growing
    growing_regions = len(growth_metrics[growth_metrics['trend'] == 'Growing'])
    total_regions = len(growth_metrics)
    
    kpis = [
        {
            'title': 'Top Growth Region',
            'value': top_growth_region['region'],
            'subtitle': f"{top_growth_region['total_growth_pct']:.1f}% growth",
            'icon': '📈',
            'color': 'success'
        },
        {
            'title': 'Average Growth',
            'value': f"{avg_growth:.1f}%",
            'subtitle': 'Across all regions',
            'icon': '💹',
            'color': 'info'
        },
        {
            'title': 'Growing Markets',
            'value': f"{growing_regions}/{total_regions}",
            'subtitle': 'Regions with positive growth',
            'icon': '🏘️',
            'color': 'primary'
        },
        {
            'title': 'Total Properties',
            'value': f"{len(raw_data):,}",
            'subtitle': 'Sales recorded',
            'icon': '🏠',
            'color': 'warning'
        }
    ]
    
    return dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.Div([
                        html.Span(kpi['icon'], style={'fontSize': '2rem'}),
                        html.H4(kpi['title'], className="text-muted mb-2"),
                        html.H2(kpi['value'], className=f"text-{kpi['color']} mb-0"),
                        html.P(kpi['subtitle'], className="text-muted small mb-0")
                    ], className="text-center")
                ])
            ], className="shadow-sm h-100")
        ], md=3) for kpi in kpis
    ], className="mb-4")


# App layout
app.layout = dbc.Container([
    create_header(),
    create_kpi_cards(),
    create_filters(),
    
    # Main visualizations
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader(html.H5("📊 Price Trend Over Time", className="mb-0")),
                dbc.CardBody([
                    dcc.Loading(
                        dcc.Graph(id='price-trend-chart', config=CHART_CONFIG),
                        type="default"
                    )
                ])
            ], className="shadow-sm mb-4")
        ], width=12)
    ]),
    
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader(html.H5("🗺️ Regional Price Heatmap", className="mb-0")),
                dbc.CardBody([
                    dcc.Loading(
                        dcc.Graph(id='heatmap-chart', config=CHART_CONFIG),
                        type="default"
                    )
                ])
            ], className="shadow-sm mb-4")
        ], md=6),
        dbc.Col([
            dbc.Card([
                dbc.CardHeader(html.H5("📈 Growth Rate Comparison", className="mb-0")),
                dbc.CardBody([
                    dcc.Loading(
                        dcc.Graph(id='growth-chart', config=CHART_CONFIG),
                        type="default"
                    )
                ])
            ], className="shadow-sm mb-4")
        ], md=6)
    ]),
    
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardHeader(html.H5("📋 Regional Growth Metrics", className="mb-0")),
                dbc.CardBody([
                    html.Div(id='metrics-table')
                ])
            ], className="shadow-sm mb-4")
        ], width=12)
    ]),
    
    # Footer
    html.Footer([
        html.Hr(),
        html.P([
            "Real Estate Price Dashboard | Built with ",
            html.A("Dash & Plotly", href="https://plotly.com/dash/", target="_blank"),
            f" | Data updated: {datetime.now().strftime('%B %d, %Y')}"
        ], className="text-center text-muted small")
    ], className="mt-5 mb-3")
    
], fluid=True, style={'backgroundColor': COLOR_SCHEME['background']})


# Callbacks
@app.callback(
    [Output('price-trend-chart', 'figure'),
     Output('heatmap-chart', 'figure'),
     Output('growth-chart', 'figure'),
     Output('metrics-table', 'children')],
    [Input('region-filter', 'value'),
     Input('date-filter', 'start_date'),
     Input('date-filter', 'end_date'),
     Input('agg-method', 'value'),
     Input('chart-type', 'value')]
)
def update_dashboard(selected_regions, start_date, end_date, agg_method, chart_type):
    """Update all dashboard visualizations based on filters"""
    
    if processed_data.empty:
        empty_fig = go.Figure()
        empty_fig.add_annotation(
            text="No data available",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False
        )
        return empty_fig, empty_fig, empty_fig, html.Div("No data available")
    
    # Filter data
    filtered_data = processed_data.copy()
    
    # Filter by date
    if start_date and end_date:
        filtered_data = filtered_data[
            (filtered_data['date'] >= start_date) & 
            (filtered_data['date'] <= end_date)
        ]
    
    # Filter by region
    if selected_regions and 'all' not in selected_regions:
        if isinstance(selected_regions, str):
            selected_regions = [selected_regions]
        filtered_data = filtered_data[filtered_data['region'].isin(selected_regions)]
    
    # Price Trend Chart
    if chart_type == 'line':
        trend_fig = px.line(
            filtered_data,
            x='date',
            y='avg_price',
            color='region',
            title='',
            labels={'date': 'Date', 'avg_price': 'Average Price ($)', 'region': 'Region'},
            color_discrete_sequence=REGION_COLORS['default']
        )
    else:  
        # area chart instead
        trend_fig = px.area(
            filtered_data,
            x='date',
            y='avg_price',
            color='region',
            title='',
            labels={'date': 'Date', 'avg_price': 'Average Price ($)', 'region': 'Region'},
            color_discrete_sequence=REGION_COLORS['default']
        )
    
    trend_fig.update_layout(
        hovermode='x unified',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=50, r=20, t=20, b=50)
    )
    trend_fig.update_yaxes(tickprefix="$", tickformat=",.0f")
    
    # make the heatmap
    pivot_data = filtered_data.pivot_table(
        values='avg_price',
        index='region',
        columns=filtered_data['date'].dt.strftime('%Y-%m'),
        aggfunc='mean'
    )
    
    heatmap_fig = go.Figure(data=go.Heatmap(
        z=pivot_data.values,
        x=pivot_data.columns,
        y=pivot_data.index,
        colorscale='YlOrRd',
        hovertemplate='Region: %{y}<br>Date: %{x}<br>Avg Price: $%{z:,.0f}<extra></extra>',
        colorbar=dict(title="Price ($)")
    ))
    
    heatmap_fig.update_layout(
        xaxis_title="Time Period",
        yaxis_title="Region",
        margin=dict(l=100, r=20, t=20, b=50)
    )
    
    # calculate growth for each region
    region_growth = filtered_data.groupby('region').apply(
        lambda x: ((x['avg_price'].iloc[-1] - x['avg_price'].iloc[0]) / x['avg_price'].iloc[0] * 100)
        if len(x) > 1 else 0
    ).reset_index(name='growth_pct')
    
    region_growth = region_growth.sort_values('growth_pct', ascending=True)
    
    growth_fig = go.Figure(go.Bar(
        y=region_growth['region'],
        x=region_growth['growth_pct'],
        orientation='h',
        marker=dict(
            color=region_growth['growth_pct'],
            colorscale='RdYlGn',
            showscale=False
        ),
        hovertemplate='%{y}<br>Growth: %{x:.1f}%<extra></extra>'
    ))
    
    growth_fig.update_layout(
        xaxis_title="Growth Rate (%)",
        yaxis_title="Region",
        margin=dict(l=100, r=20, t=20, b=50)
    )
    
    # create the metrics table
    if selected_regions and 'all' not in selected_regions:
        if isinstance(selected_regions, str):
            selected_regions = [selected_regions]
        filtered_metrics = growth_metrics[growth_metrics['region'].isin(selected_regions)]
    else:
        filtered_metrics = growth_metrics
    
    table = dbc.Table([
        html.Thead(html.Tr([
            html.Th("Region"),
            html.Th("Current Price"),
            html.Th("Total Growth"),
            html.Th("Avg Monthly Growth"),
            html.Th("Trend")
        ])),
        html.Tbody([
            html.Tr([
                html.Td(row['region']),
                html.Td(f"${row['last_price']:,.0f}"),
                html.Td(
                    f"{row['total_growth_pct']:.1f}%",
                    className="text-success" if row['total_growth_pct'] > 0 else "text-danger"
                ),
                html.Td(f"{row['avg_monthly_growth_pct']:.2f}%"),
                html.Td([
                    dbc.Badge(
                        row['trend'],
                        color="success" if row['trend'] == 'Growing' else 
                              ("warning" if row['trend'] == 'Stable' else "danger"),
                        className="me-1"
                    )
                ])
            ]) for _, row in filtered_metrics.iterrows()
        ])
    ], striped=True, bordered=True, hover=True, responsive=True, size='sm')
    
    return trend_fig, heatmap_fig, growth_fig, table


if __name__ == '__main__':
    # Check if data exists
    if not os.path.exists(DATA_PATH):
        print("\n⚠️  Warning: No data file found!")
        print(f"Please run 'python generate_data.py' to create sample data,")
        print(f"or add your own data file to: {DATA_PATH}\n")
    
    # Run the app
    app.run_server(debug=True, host='0.0.0.0', port=DASHBOARD_PORT)
