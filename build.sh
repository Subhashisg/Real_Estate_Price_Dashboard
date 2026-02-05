#!/usr/bin/env bash
# exit on error
set -o errexit

pip install -r requirements.txt

# create data directory if it doesn't exist
mkdir -p data

# generate sample data for the dashboard
echo "Generating sample real estate data..."
python generate_data.py

echo "Build completed successfully!"
