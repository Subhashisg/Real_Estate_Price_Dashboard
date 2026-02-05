"""
Automated setup script for Real Estate Price Dashboard
Run this script to set up the project automatically
"""

import subprocess
import sys
import os

def print_header(message):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"  {message}")
    print("=" * 60 + "\n")

def run_command(command, description):
    """Run a shell command and handle errors"""
    print(f"⏳ {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, 
                              capture_output=True, text=True)
        print(f"✓ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error: {e}")
        print(f"  Output: {e.output}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    print_header("Checking Python Version")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 8:
        print("✓ Python version is compatible")
        return True
    else:
        print("✗ Python 3.8 or higher is required")
        return False

def create_virtual_environment():
    """Create a virtual environment"""
    print_header("Creating Virtual Environment")
    
    if os.path.exists('venv'):
        print("Virtual environment already exists")
        return True
    
    return run_command(
        f"{sys.executable} -m venv venv",
        "Creating virtual environment"
    )

def install_dependencies():
    """Install required Python packages"""
    print_header("Installing Dependencies")
    
    # Determine the correct pip path
    if os.name == 'nt':  # Windows
        pip_path = os.path.join('venv', 'Scripts', 'pip')
    else:  # Unix/Linux/Mac
        pip_path = os.path.join('venv', 'bin', 'pip')
    
    # Upgrade pip first
    run_command(
        f"{pip_path} install --upgrade pip",
        "Upgrading pip"
    )
    
    # Install requirements
    return run_command(
        f"{pip_path} install -r requirements.txt",
        "Installing dependencies from requirements.txt"
    )

def create_data_directory():
    """Create data directory if it doesn't exist"""
    print_header("Setting Up Data Directory")
    
    if not os.path.exists('data'):
        os.makedirs('data')
        print("✓ Created data directory")
    else:
        print("Data directory already exists")
    
    return True

def generate_sample_data():
    """Generate sample data"""
    print_header("Generating Sample Data")
    
    if os.path.exists('data/real_estate_data.csv'):
        response = input("Sample data already exists. Regenerate? (y/n): ")
        if response.lower() != 'y':
            print("Skipping data generation")
            return True
    
    # Determine the correct python path
    if os.name == 'nt':  # Windows
        python_path = os.path.join('venv', 'Scripts', 'python')
    else:  # Unix/Linux/Mac
        python_path = os.path.join('venv', 'bin', 'python')
    
    return run_command(
        f"{python_path} generate_data.py",
        "Generating sample real estate data"
    )

def test_installation():
    """Test if the installation was successful"""
    print_header("Testing Installation")
    
    try:
        # Try importing required modules
        import pandas
        import numpy
        import plotly
        import dash
        
        print("✓ All required packages are importable")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def print_next_steps():
    """Print instructions for next steps"""
    print_header("Setup Complete! 🎉")
    
    print("Your Real Estate Price Dashboard is ready to run!\n")
    print("Next steps:\n")
    print("1. Activate the virtual environment:")
    
    if os.name == 'nt':  # Windows
        print("   venv\\Scripts\\activate")
    else:  # Unix/Linux/Mac
        print("   source venv/bin/activate")
    
    print("\n2. Run the dashboard:")
    print("   python app.py")
    
    print("\n3. Open your browser:")
    print("   http://localhost:8050")
    
    print("\n📚 Documentation:")
    print("   - README.md: Complete documentation")
    print("   - QUICKSTART.md: Quick start guide")
    print("   - DEPLOYMENT.md: Deployment instructions")
    print("   - POWER_BI_GUIDE.md: Power BI integration")
    
    print("\n💡 Useful commands:")
    print("   python generate_data.py    # Generate new sample data")
    print("   python data_processing.py  # Process custom data")
    print("   python app.py              # Run dashboard")
    
    print("\n🐛 Troubleshooting:")
    print("   - Check README.md for common issues")
    print("   - Visit: https://github.com/Subhashisg/Real_Estate_Price_Dashboard/issues")
    
    print("\n" + "=" * 60)
    print("Happy analyzing! 📊🏠")
    print("=" * 60 + "\n")

def main():
    """Main setup function"""
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   Real Estate Price Trend Visualization Dashboard        ║
║                   Setup Script                            ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """)
    
    steps = [
        ("Python Version Check", check_python_version),
        ("Virtual Environment", create_virtual_environment),
        ("Dependencies", install_dependencies),
        ("Data Directory", create_data_directory),
        ("Sample Data", generate_sample_data),
        ("Installation Test", test_installation)
    ]
    
    failed_steps = []
    
    for step_name, step_func in steps:
        if not step_func():
            failed_steps.append(step_name)
            response = input(f"\n⚠️  {step_name} failed. Continue anyway? (y/n): ")
            if response.lower() != 'y':
                print("\nSetup aborted.")
                sys.exit(1)
    
    if failed_steps:
        print("\n⚠️  Setup completed with some issues:")
        for step in failed_steps:
            print(f"   - {step}")
        print("\nPlease review the errors above and fix them manually.")
    
    print_next_steps()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n✗ Unexpected error: {e}")
        sys.exit(1)
