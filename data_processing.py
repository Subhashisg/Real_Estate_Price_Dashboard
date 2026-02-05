# data processing stuff
# handles cleaning and transforming the real estate data

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')  # ignore annoying warnings


class DataProcessor:
    # main class for processing data
    
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None
        self.processed_df = None
        
    def load_data(self):
        # load csv or excel file
        try:
            if self.file_path.endswith('.csv'):
                self.df = pd.read_csv(self.file_path)
            elif self.file_path.endswith(('.xlsx', '.xls')):
                self.df = pd.read_excel(self.file_path)
            else:
                raise ValueError("Unsupported file format. Please use CSV or Excel files.")
            
            print(f"✓ Data loaded successfully: {len(self.df)} records")
            return self.df
        except Exception as e:
            print(f"✗ Error loading data: {str(e)}")
            raise
    
    def clean_data(self):
        if self.df is None:
            raise ValueError("No data loaded. Call load_data() first.")
        
        print("\n--- Data Cleaning ---")
        initial_rows = len(self.df)
        
        # make column names lowercase and remove spaces
        self.df.columns = self.df.columns.str.strip().str.lower().str.replace(' ', '_')
        
        # check if we have the columns we need
        required_columns = ['date', 'region', 'property_price']
        missing_cols = [col for col in required_columns if col not in self.df.columns]
        
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
        
        # fix the date column
        try:
            self.df['date'] = pd.to_datetime(self.df['date'])
            print(f"✓ Date column converted to datetime")
        except Exception as e:
            print(f"✗ Error converting date column: {str(e)}")
            raise
        
        # deal with missing values
        missing_before = self.df.isnull().sum().sum()
        
        # drop rows where critical stuff is missing
        self.df = self.df.dropna(subset=['date', 'region', 'property_price'])
        
        # fill in optional stuff
        if 'property_type' in self.df.columns:
            self.df['property_type'].fillna('Unknown', inplace=True)
        
        if 'area_size' in self.df.columns:
            # use median for missing area sizes
            self.df['area_size'].fillna(self.df['area_size'].median(), inplace=True)
        
        print(f"✓ Removed {missing_before} missing values")
        
        # get rid of duplicates
        duplicates = self.df.duplicated().sum()
        self.df = self.df.drop_duplicates()
        print(f"✓ Removed {duplicates} duplicate records")
        
        # remove crazy outliers (beyond 3 std devs)
        mean_price = self.df['property_price'].mean()
        std_price = self.df['property_price'].std()
        self.df = self.df[
            (self.df['property_price'] >= mean_price - 3*std_price) & 
            (self.df['property_price'] <= mean_price + 3*std_price)
        ]
        
        # Ensure positive prices
        self.df = self.df[self.df['property_price'] > 0]
        
        final_rows = len(self.df)
        print(f"✓ Data cleaned: {initial_rows} → {final_rows} records ({initial_rows - final_rows} removed)")
        
        return self.df
    
    def aggregate_data(self, freq='M', agg_func='mean'):
        # group by time period and region
        if self.df is None:
            raise ValueError("No data loaded. Call load_data() and clean_data() first.")
        
        print(f"\n--- Data Aggregation ({agg_func} by {freq}) ---")
        
        # make a period column
        self.df['period'] = self.df['date'].dt.to_period(freq)
        
        # group everything
        agg_dict = {'property_price': agg_func}
        
        # add count too
        agg_dict['date'] = 'count'
        
        self.processed_df = self.df.groupby(['period', 'region']).agg(agg_dict).reset_index()
        self.processed_df.columns = ['period', 'region', 'avg_price', 'count']
        
        # Convert period back to timestamp
        self.processed_df['date'] = self.processed_df['period'].dt.to_timestamp()
        
        # Calculate price change percentage
        self.processed_df = self.processed_df.sort_values(['region', 'date'])
        self.processed_df['price_change_pct'] = self.processed_df.groupby('region')['avg_price'].pct_change() * 100
        
        print(f"✓ Data aggregated: {len(self.processed_df)} records")
        print(f"  Regions: {self.processed_df['region'].nunique()}")
        print(f"  Time periods: {self.processed_df['date'].nunique()}")
        
        return self.processed_df
    
    def calculate_growth_metrics(self):
        # figure out growth stats for each region
        if self.processed_df is None:
            raise ValueError("No processed data. Call aggregate_data() first.")
        
        print("\n--- Growth Metrics ---")
        
        metrics = []
        
        for region in self.processed_df['region'].unique():
            region_data = self.processed_df[self.processed_df['region'] == region].sort_values('date')
            
            if len(region_data) < 2:
                continue
            
            # get first and last prices
            first_price = region_data.iloc[0]['avg_price']
            last_price = region_data.iloc[-1]['avg_price']
            total_growth = ((last_price - first_price) / first_price) * 100
            avg_monthly_growth = region_data['price_change_pct'].mean()
            volatility = region_data['price_change_pct'].std()
            
            metrics.append({
                'region': region,
                'first_price': first_price,
                'last_price': last_price,
                'total_growth_pct': total_growth,
                'avg_monthly_growth_pct': avg_monthly_growth,
                'volatility': volatility,
                'trend': 'Growing' if total_growth > 5 else ('Stable' if total_growth > -5 else 'Declining')
            })
        
        metrics_df = pd.DataFrame(metrics).sort_values('total_growth_pct', ascending=False)
        
        print(f"✓ Growth metrics calculated for {len(metrics_df)} regions")
        
        return metrics_df
    
    def save_processed_data(self, output_path):
        """Save processed data to CSV"""
        if self.processed_df is None:
            raise ValueError("No processed data to save.")
        
        self.processed_df.to_csv(output_path, index=False)
        print(f"\n✓ Processed data saved to: {output_path}")
        
    def get_summary_statistics(self):
        """Get summary statistics of the dataset"""
        if self.df is None:
            raise ValueError("No data loaded.")
        
        print("\n=== Dataset Summary ===")
        print(f"Total records: {len(self.df)}")
        print(f"Date range: {self.df['date'].min()} to {self.df['date'].max()}")
        print(f"Regions: {self.df['region'].nunique()}")
        print(f"\nPrice statistics:")
        print(self.df['property_price'].describe())
        
        return self.df.describe()


def process_real_estate_data(input_file, output_file=None, freq='M', agg_func='mean'):
    """
    Complete data processing pipeline
    
    Args:
        input_file (str): Path to input data file
        output_file (str): Path to save processed data (optional)
        freq (str): Aggregation frequency
        agg_func (str): Aggregation function
    
    Returns:
        tuple: (processed_df, metrics_df)
    """
    processor = DataProcessor(input_file)
    
    # Load and clean data
    processor.load_data()
    processor.clean_data()
    processor.get_summary_statistics()
    
    # Aggregate and calculate metrics
    processed_df = processor.aggregate_data(freq=freq, agg_func=agg_func)
    metrics_df = processor.calculate_growth_metrics()
    
    # Save if output path provided
    if output_file:
        processor.save_processed_data(output_file)
    
    return processed_df, metrics_df


if __name__ == "__main__":
    # Example usage
    try:
        processed_data, growth_metrics = process_real_estate_data(
            'data/real_estate_data.csv',
            'data/processed_data.csv'
        )
        
        print("\n=== Top 5 Growing Regions ===")
        print(growth_metrics.head())
        
    except Exception as e:
        print(f"\nError: {str(e)}")
        print("Please ensure the data file exists in the 'data' directory.")
