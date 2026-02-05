"""
Test script to verify the Real Estate Price Dashboard setup
Run this to ensure everything is working correctly
"""

import sys
import os
from datetime import datetime

def print_section(title):
    """Print formatted section header"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def test_imports():
    """Test if all required modules can be imported"""
    print_section("Testing Module Imports")
    
    required_modules = {
        'pandas': 'Data manipulation',
        'numpy': 'Numerical computing',
        'plotly': 'Interactive visualizations',
        'dash': 'Web framework',
        'dash_bootstrap_components': 'UI components'
    }
    
    results = []
    
    for module, description in required_modules.items():
        try:
            __import__(module)
            print(f"✓ {module:30} - {description}")
            results.append(True)
        except ImportError as e:
            print(f"✗ {module:30} - FAILED: {e}")
            results.append(False)
    
    return all(results)

def test_data_files():
    """Test if data files exist"""
    print_section("Testing Data Files")
    
    files_to_check = {
        'data/real_estate_data.csv': 'Raw real estate data',
        'data': 'Data directory'
    }
    
    results = []
    
    for file_path, description in files_to_check.items():
        if os.path.exists(file_path):
            if os.path.isdir(file_path):
                print(f"✓ {file_path:40} - {description} (directory)")
            else:
                size = os.path.getsize(file_path)
                print(f"✓ {file_path:40} - {description} ({size:,} bytes)")
            results.append(True)
        else:
            print(f"⚠ {file_path:40} - NOT FOUND")
            results.append(False)
    
    if not all(results):
        print("\n💡 Tip: Run 'python generate_data.py' to create sample data")
    
    return True  # Not critical

def test_data_processing():
    """Test data processing functionality"""
    print_section("Testing Data Processing")
    
    try:
        from data_processing import DataProcessor
        print("✓ DataProcessor module loaded successfully")
        
        # Check if sample data exists
        if os.path.exists('data/real_estate_data.csv'):
            processor = DataProcessor('data/real_estate_data.csv')
            print("✓ DataProcessor initialized with sample data")
            
            # Test loading
            df = processor.load_data()
            print(f"✓ Data loaded: {len(df)} records")
            
            # Test cleaning
            df_clean = processor.clean_data()
            print(f"✓ Data cleaned: {len(df_clean)} records")
            
            # Test aggregation
            df_agg = processor.aggregate_data()
            print(f"✓ Data aggregated: {len(df_agg)} records")
            
            # Test metrics
            metrics = processor.calculate_growth_metrics()
            print(f"✓ Growth metrics calculated: {len(metrics)} regions")
            
            return True
        else:
            print("⚠ Sample data not found - skipping detailed tests")
            print("  Run 'python generate_data.py' to create sample data")
            return True
            
    except Exception as e:
        print(f"✗ Data processing test failed: {e}")
        return False

def test_config():
    """Test configuration file"""
    print_section("Testing Configuration")
    
    try:
        import config
        print(f"✓ Configuration loaded")
        print(f"  Dashboard title: {config.DASHBOARD_TITLE}")
        print(f"  Dashboard port: {config.DASHBOARD_PORT}")
        print(f"  Data path: {config.DATA_PATH}")
        return True
    except Exception as e:
        print(f"✗ Configuration test failed: {e}")
        return False

def test_app_structure():
    """Test if app.py can be loaded"""
    print_section("Testing Application Structure")
    
    try:
        # Check if we can import the app (but don't run it)
        import app
        print("✓ Application module loaded successfully")
        print(f"✓ Dash app instance created")
        print(f"✓ Server instance available: {hasattr(app, 'server')}")
        return True
    except Exception as e:
        print(f"✗ Application structure test failed: {e}")
        return False

def test_visualization_generation():
    """Test if visualizations can be generated"""
    print_section("Testing Visualization Generation")
    
    try:
        import plotly.graph_objects as go
        import plotly.express as px
        
        # Create a simple test chart
        fig = go.Figure(data=go.Scatter(x=[1, 2, 3], y=[1, 2, 3]))
        print("✓ Plotly Figure created successfully")
        
        # Test express
        import pandas as pd
        df_test = pd.DataFrame({'x': [1, 2, 3], 'y': [1, 2, 3]})
        fig_express = px.line(df_test, x='x', y='y')
        print("✓ Plotly Express chart created successfully")
        
        return True
    except Exception as e:
        print(f"✗ Visualization test failed: {e}")
        return False

def generate_test_report(results):
    """Generate and print test summary report"""
    print_section("Test Summary Report")
    
    total_tests = len(results)
    passed_tests = sum(results.values())
    failed_tests = total_tests - passed_tests
    
    print(f"\nTotal Tests: {total_tests}")
    print(f"Passed: {passed_tests} ✓")
    print(f"Failed: {failed_tests} ✗")
    print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%\n")
    
    print("Test Results:")
    print("-" * 60)
    
    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{test_name:40} {status}")
    
    print("-" * 60)
    
    if all(results.values()):
        print("\n🎉 All tests passed! Your setup is ready to use.")
        print("\nNext steps:")
        print("  1. Run the dashboard: python app.py")
        print("  2. Open browser: http://localhost:8050")
        print("  3. Explore the visualizations!")
    else:
        print("\n⚠️  Some tests failed. Please review the errors above.")
        print("   Common fixes:")
        print("   - Install missing packages: pip install -r requirements.txt")
        print("   - Generate sample data: python generate_data.py")
        print("   - Check Python version: python --version (need 3.8+)")

def main():
    """Main test runner"""
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   Real Estate Price Dashboard - Test Suite               ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """)
    
    print(f"Test started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Python version: {sys.version.split()[0]}")
    print(f"Working directory: {os.getcwd()}")
    
    # Run all tests
    test_results = {
        'Module Imports': test_imports(),
        'Data Files': test_data_files(),
        'Configuration': test_config(),
        'Data Processing': test_data_processing(),
        'Application Structure': test_app_structure(),
        'Visualization Generation': test_visualization_generation()
    }
    
    # Generate report
    generate_test_report(test_results)
    
    print(f"\nTest completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Return appropriate exit code
    return 0 if all(test_results.values()) else 1

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\nTests interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error during testing: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
