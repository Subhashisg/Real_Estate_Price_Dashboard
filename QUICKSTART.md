# 🚀 Quick Start Guide

Get your Real Estate Price Dashboard up and running in 5 minutes!

## Quick Installation

### 1. Clone the Repository
```bash
git clone https://github.com/Subhashisg/Real_Estate_Price_Dashboard.git
cd Real_Estate_Price_Dashboard
```

### 2. Set Up Environment
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Generate Sample Data
```bash
python generate_data.py
```

### 4. Run Dashboard
```bash
python app.py
```

### 5. Open Browser
Navigate to: **http://localhost:8050**

## 🎯 That's It!

You now have a fully functional real estate price dashboard running locally.

## Next Steps

- **Customize Data**: Replace sample data with your own in the `data/` folder
- **Deploy Online**: Follow deployment guide in [README.md](README.md#deployment)
- **Power BI Integration**: See [POWER_BI_GUIDE.md](POWER_BI_GUIDE.md)

## Common Commands

```bash
# Generate new sample data
python generate_data.py

# Process custom data
python data_processing.py

# Run dashboard
python app.py

# Install new dependencies
pip install package_name
pip freeze > requirements.txt
```

## Troubleshooting

**Problem**: Port 8050 already in use  
**Solution**: Change port in `config.py` or run: `python app.py --port 8051`

**Problem**: Module not found  
**Solution**: Ensure virtual environment is activated and dependencies installed

**Problem**: No data showing  
**Solution**: Run `python generate_data.py` to create sample data

## Need Help?

- 📖 [Full Documentation](README.md)
- 🐛 [Report Issues](https://github.com/Subhashisg/Real_Estate_Price_Dashboard/issues)
- 💬 [Discussions](https://github.com/Subhashisg/Real_Estate_Price_Dashboard/discussions)

---

**Happy Building! 🏠📊**
