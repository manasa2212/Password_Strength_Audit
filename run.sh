#!/bin/bash

echo "Installing required packages..."
sudo apt update
cd ~
python3 -m venv venv
source venv/bin/activate
pip install flask
deactivate
cd ~
sudo apt install make gcc
wget http://sourceforge.net/projects/pwgen/files/pwgen/2.08/pwgen-2.08.tar.gz
tar -xvzf pwgen-2.08.tar.gz
cd pwgen-2.08
./configure
make
sudo make install
cd ~
cd password_checker
sudo apt install cracklib-runtime


echo "All packages installed."

# Optional: Show message to run the project
echo "Now run the project using: python3 app.py"