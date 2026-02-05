# 🏠 Real Estate Price Trend Visualization Dashboard

An interactive web-based dashboard for visualizing and analyzing real estate price trends across different regions. Built with Python, Plotly, and Dash, this project provides comprehensive insights into property market dynamics, growth patterns, and regional comparisons.

![Dashboard Preview](https://img.shields.io/badge/Status-Active-success)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Plotly](https://img.shields.io/badge/Plotly-5.18-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 📋 Table of Contents

- [Features](#-features)
- [Demo](#-demo)
- [Technologies Used](#-technologies-used)
- [Installation](#-installation)
- [Usage](#-usage)
- [Data Requirements](#-data-requirements)
- [Dashboard Features](#-dashboard-features)
- [Deployment](#-deployment)
- [Power BI Integration](#-power-bi-integration)
- [Project Structure](#-project-structure)
- [Key Insights](#-key-insights)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Features

- **📊 Interactive Time-Series Visualization**: Track property price movements over time with line and area charts
- **🗺️ Regional Heatmap**: Visualize price intensity and growth patterns across different regions
- **📈 Growth Rate Analysis**: Compare growth rates across regions with intuitive bar charts
- **🎯 Smart Filtering**: Filter data by region, date range, and aggregation method
- **💹 Real-Time KPIs**: Key performance indicators showing top growth regions and market trends
- **📱 Responsive Design**: Mobile-friendly interface that works on all devices
- **🚀 Easy Deployment**: One-click deployment to Render cloud platform
- **🔄 Power BI Compatible**: Export processed data for Power BI desktop analysis

## 🎥 Demo

**Live Dashboard**: [View Demo](https://your-dashboard-url.onrender.com) *(Update after deployment)*

### Dashboard Screenshots

*Add screenshots of your dashboard here after running it*

## 🛠️ Technologies Used

### Backend & Processing
- **Python 3.11**: Core programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations

### Visualization & Dashboard
- **Plotly**: Interactive charts and graphs
- **Dash**: Web application framework
- **Dash Bootstrap Components**: UI styling

### Deployment
- **Render**: Cloud platform for hosting
- **Gunicorn**: WSGI HTTP server

### Optional
- **Power BI Desktop**: Advanced business intelligence visualization

## 📥 Installation

### Prerequisites

- Python 3.11 or higher
- Git
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone https://github.com/Subhashisg/Real_Estate_Price_Dashboard.git
cd Real_Estate_Price_Dashboard
```

### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Generate Sample Data

If you don't have real estate data, generate sample data:

```bash
python generate_data.py
```

This creates a CSV file with synthetic real estate data in the `data/` directory.

### Run the Dashboard Locally

```bash
python app.py
```

Open your browser and navigate to:
```
http://localhost:8050
```

### Process Custom Data

To use your own dataset:

1. Place your CSV or Excel file in the `data/` folder
2. Update the `DATA_PATH` in `config.py`
3. Run the processing script:

```bash
python data_processing.py
```

## 📊 Data Requirements

Your dataset should include the following columns:

| Column Name | Type | Description | Required |
|------------|------|-------------|----------|
| `Date` | Date | Sale date (YYYY-MM-DD) | ✅ Yes |
| `Region` | String | City, district, or area name | ✅ Yes |
| `Property_Price` | Float | Sold price in currency | ✅ Yes |
| `Property_Type` | String | House, Apartment, Condo, etc. | ⚪ Optional |
| `Area_Size` | Float | Property size in square feet | ⚪ Optional |

### Example Data Format

```csv
Date,Region,Property_Price,Property_Type,Area_Size
2024-01-15,Downtown,450000,Apartment,1200
2024-01-20,Suburbs,350000,House,2500
2024-02-10,Waterfront,650000,Condo,1800
```

## 🎨 Dashboard Features

### 1. Interactive Filters

- **Region Selection**: Choose one or multiple regions to analyze
- **Date Range**: Filter data by custom date ranges
- **Aggregation Method**: Switch between average and median prices
- **Chart Type**: Toggle between line and area charts

### 2. Key Performance Indicators (KPIs)

- **Top Growth Region**: Region with highest price appreciation
- **Average Growth**: Overall market growth rate
- **Growing Markets**: Number of regions showing positive trends
- **Total Properties**: Total sales recorded in dataset

### 3. Visualizations

#### A. Price Trend Over Time
- Interactive line/area chart showing price evolution
- Multi-region comparison
- Hover tooltips with detailed information

#### B. Regional Price Heatmap
- Color-coded intensity map
- Time vs. Region matrix
- Identify hot spots and trends

#### C. Growth Rate Comparison
- Horizontal bar chart
- Color-coded by performance (green=growth, red=decline)
- Easy regional comparison

#### D. Growth Metrics Table
- Detailed statistics per region
- Current prices and growth percentages
- Trend indicators (Growing/Stable/Declining)

## 🌐 Deployment

### Deploy to Render

#### Method 1: Automatic Deployment (Recommended)

1. **Fork this repository** to your GitHub account

2. **Sign up** at [Render.com](https://render.com)

3. **Create a new Web Service**:
   - Connect your GitHub repository
   - Select the forked repository
   - Render will auto-detect `render.yaml`

4. **Deploy**:
   - Click "Create Web Service"
   - Wait for deployment to complete
   - Access your dashboard via the provided URL

#### Method 2: Manual Deployment

1. **Login to Render**

2. **Create Web Service**:
   - Runtime: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:server --bind 0.0.0.0:$PORT`

3. **Environment Variables** (if needed):
   ```
   PYTHON_VERSION=3.11.0
   ```

4. **Deploy and Access**

### Update Deployment

Push changes to your GitHub repository, and Render will automatically redeploy.

## 💼 Power BI Integration

### Export Data for Power BI

1. **Run data processing**:
   ```bash
   python data_processing.py
   ```

2. **Processed data** is saved to `data/processed_data.csv`

### Import to Power BI Desktop

1. Open **Power BI Desktop**
2. Click **Get Data** → **Text/CSV**
3. Select `data/processed_data.csv`
4. Click **Load**

### Creating Visualizations in Power BI

#### 1. Time Series Line Chart
- **X-axis**: `date`
- **Y-axis**: `avg_price`
- **Legend**: `region`

#### 2. Regional Map (if geo-data available)
- Install Map visual
- **Location**: `region`
- **Size**: `avg_price`

#### 3. Growth Matrix
- **Rows**: `region`
- **Columns**: `period`
- **Values**: `avg_price` (show as heatmap)

#### 4. KPI Cards
- Create measures for:
  - Total growth
  - Average price
  - Top performing region

### Power BI Dashboard Template

See [POWER_BI_GUIDE.md](POWER_BI_GUIDE.md) for detailed instructions and template file.

## 📁 Project Structure

```
Real_Estate_Price_Dashboard/
│
├── app.py                      # Main Dash application
├── data_processing.py          # Data cleaning and aggregation
├── generate_data.py            # Sample data generator
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
├── render.yaml                 # Render deployment config
├── Procfile                    # Process file for deployment
├── .gitignore                  # Git ignore rules
├── README.md                   # Project documentation
├── POWER_BI_GUIDE.md          # Power BI integration guide
│
├── data/                       # Data directory
│   ├── real_estate_data.csv   # Raw data
│   └── processed_data.csv     # Processed data
│
└── assets/                     # Static assets (optional)
    └── style.css              # Custom CSS
```

## 🔍 Key Insights

This dashboard helps you discover:

### 1. **Price Trends**
- Historical price movements
- Seasonal patterns
- Long-term growth trajectories

### 2. **Regional Comparison**
- Which regions have highest appreciation
- Market stability indicators
- Investment opportunities

### 3. **Growth Patterns**
- Fast-growing vs. stable markets
- Volatility analysis
- Risk assessment

### 4. **Market Dynamics**
- Supply and demand indicators
- Price correlations
- Future predictions (with additional modeling)

## 📈 Sample Analysis Results

*(These will be generated from your actual data)*

### Top 5 Growing Regions (Sample)
1. **Waterfront**: +15.2% total growth
2. **Downtown**: +12.8% total growth
3. **Business District**: +10.5% total growth
4. **Uptown**: +8.3% total growth
5. **Historic District**: +6.7% total growth

### Market Insights
- **Average Market Growth**: 9.1%
- **Most Stable Region**: Suburbs (lowest volatility)
- **Highest Volatility**: Waterfront
- **Best Investment Period**: Q1 2023 - Q4 2023

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**:
   ```bash
   git checkout -b feature/YourFeature
   ```
3. **Commit your changes**:
   ```bash
   git commit -m "Add YourFeature"
   ```
4. **Push to the branch**:
   ```bash
   git push origin feature/YourFeature
   ```
5. **Open a Pull Request**

### Areas for Contribution
- Additional visualization types
- Predictive modeling features
- Enhanced filtering options
- Performance optimizations
- Documentation improvements

## 🐛 Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError: No module named 'pandas'`
- **Solution**: Ensure virtual environment is activated and run `pip install -r requirements.txt`

**Issue**: `FileNotFoundError: data/real_estate_data.csv`
- **Solution**: Run `python generate_data.py` to create sample data

**Issue**: Dashboard not loading on Render
- **Solution**: Check Render logs for errors, ensure `gunicorn` is in requirements.txt

**Issue**: Empty visualizations
- **Solution**: Verify data format matches requirements, check column names

## 📝 Future Enhancements

- [ ] Predictive price modeling using ML
- [ ] Property type breakdown analysis
- [ ] Comparative market analysis (CMA)
- [ ] Export reports to PDF
- [ ] Email alerts for price changes
- [ ] Integration with real estate APIs
- [ ] Multi-language support
- [ ] Dark mode theme

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Subhashi SG**
- GitHub: [@Subhashisg](https://github.com/Subhashisg)
- Project Link: [Real Estate Price Dashboard](https://github.com/Subhashisg/Real_Estate_Price_Dashboard)

## 🙏 Acknowledgments

- [Plotly](https://plotly.com/) for amazing visualization library
- [Dash](https://dash.plotly.com/) for the web framework
- [Render](https://render.com/) for hosting platform
- Real estate data providers and open datasets

## 📧 Contact

For questions, feedback, or collaboration opportunities:
- **Email**: your.email@example.com
- **LinkedIn**: [Your LinkedIn Profile]
- **GitHub Issues**: [Report Issues](https://github.com/Subhashisg/Real_Estate_Price_Dashboard/issues)

---

⭐ **Star this repository** if you find it helpful!

**Made with ❤️ for the real estate analytics community**
