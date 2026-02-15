#!/bin/bash

# ----------------------------------------------------------------------------------------------------
# Script Name: install.sh
# Description: Automates the installation of all software and services for ldb_inkypi
# ----------------------------------------------------------------------------------------------------

set -e # Exit on error.


# Install system dependencies. 
echo "Installing system dependencies..."
sudo apt update
xargs -a debian-requirements.txt sudo apt install -y

# Create virtual python environment
echo "Setting up python environment..."
python3 -m venv ~/ldb_inkypi-venv
source ~/ldb_inkypi-venv/bin/activate


# Install python packages.
echo "Upgrading pip (package installer for python)"
pip install --upgrade pip

echo "Installing python packages..."
pip install -r python-requirements.txt

echo "Installation complete!"