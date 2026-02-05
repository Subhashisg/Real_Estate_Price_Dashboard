"""
Configuration file for the Real Estate Price Dashboard
"""

# File paths
DATA_PATH = 'data/real_estate_data.csv'
PROCESSED_DATA_PATH = 'data/processed_data.csv'

# Dashboard settings
DASHBOARD_TITLE = 'Real Estate Price Trend Visualization Dashboard'
DASHBOARD_PORT = 8050

# Color scheme for visualizations
COLOR_SCHEME = {
    'primary': '#1f77b4',
    'secondary': '#ff7f0e',
    'success': '#2ca02c',
    'danger': '#d62728',
    'warning': '#ff9800',
    'info': '#17a2b8',
    'background': '#f8f9fa',
    'text': '#212529'
}

# Chart configuration
CHART_CONFIG = {
    'displayModeBar': True,
    'displaylogo': False,
    'modeBarButtonsToRemove': ['pan2d', 'lasso2d', 'select2d']
}

# Region colors for consistent visualization
REGION_COLORS = {
    'default': ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', 
                '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf']
}

# Aggregation settings
DEFAULT_AGGREGATION = 'mean'
AVAILABLE_AGGREGATIONS = ['mean', 'median', 'min', 'max']

# Date format
DATE_FORMAT = '%Y-%m-%d'
DISPLAY_DATE_FORMAT = '%b %Y'
