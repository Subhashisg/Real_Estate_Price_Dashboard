# script to generate sample real estate data
# useful for testing the dashboard

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random


def generate_sample_data(
    n_regions=10,
    start_date='2020-01-01',
    end_date='2024-12-31',
    base_price=300000,
    output_file='data/real_estate_data.csv'
):
    # generates random real estate data for testing
    
    # list of regions
    regions = [
        'Downtown', 'Suburbs', 'Waterfront', 'Historic District', 'Business District',
        'North Side', 'South Side', 'East End', 'West End', 'Uptown'
    ][:n_regions]
    
    # types of properties
    property_types = ['House', 'Apartment', 'Condo', 'Townhouse', 'Villa']
    
    # set up date range
    start = pd.to_datetime(start_date)
    end = pd.to_datetime(end_date)
    date_range = pd.date_range(start, end, freq='D')
    
    # make each region have different growth rate
    region_growth_rates = {
        region: random.uniform(-0.005, 0.015) for region in regions
    }
    
    # Region volatilities
    region_volatility = {
        region: random.uniform(0.02, 0.08) for region in regions
    }
    
    print(f"Generating sample data...")
    print(f"Regions: {n_regions}")
    print(f"Date range: {start_date} to {end_date}")
    
    data = []
    
    for region in regions:
        # random number of sales per region
        n_sales = random.randint(500, 2000)
        
        # each region has different base price
        region_base = base_price * random.uniform(0.7, 1.5)
        
        # get growth stuff
        trend = region_growth_rates[region]
        volatility = region_volatility[region]
        
        for i in range(n_sales):
            # pick a random date
            sale_date = random.choice(date_range)
            
            # how many days since start
            days_elapsed = (sale_date - start).days
            
            # price calculation with growth
            growth_factor = 1 + (trend * days_elapsed / 30)  # monthly
            random_factor = 1 + np.random.normal(0, volatility)
            
            price = region_base * growth_factor * random_factor
            
            # what type of property
            prop_type = random.choice(property_types)
            
            # Area size (sqft) - correlated with price
            base_area = random.uniform(800, 3500)
            area_size = base_area * (price / region_base) * random.uniform(0.8, 1.2)
            
            data.append({
                'Date': sale_date,
                'Region': region,
                'Property_Price': round(price, 2),
                'Property_Type': prop_type,
                'Area_Size': round(area_size, 0)
            })
    
    # Create DataFrame
    df = pd.DataFrame(data)
    df = df.sort_values('Date').reset_index(drop=True)
    
    # Add some missing values randomly (2-3%)
    missing_indices = np.random.choice(df.index, size=int(len(df) * 0.02), replace=False)
    df.loc[missing_indices, 'Area_Size'] = np.nan
    
    # Save to file
    df.to_csv(output_file, index=False)
    
    print(f"\n✓ Sample data generated successfully!")
    print(f"  Total records: {len(df)}")
    print(f"  File saved: {output_file}")
    print(f"\nRegion Growth Rates:")
    for region, rate in sorted(region_growth_rates.items(), key=lambda x: x[1], reverse=True):
        print(f"  {region}: {rate*100:.2f}% per month")
    
    return df


if __name__ == "__main__":
    import os
    
    # Create data directory if it doesn't exist
    os.makedirs('data', exist_ok=True)
    
    # Generate sample data
    df = generate_sample_data(
        n_regions=10,
        start_date='2020-01-01',
        end_date='2024-12-31',
        base_price=350000,
        output_file='data/real_estate_data.csv'
    )
    
    print("\n=== Sample Data Preview ===")
    print(df.head(10))
    print(f"\n=== Data Info ===")
    print(df.info())
