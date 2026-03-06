import os
import sys

print(f"Python executable: {sys.executable}")
print(f"Current working directory: {os.getcwd()}")
script_dir = os.path.dirname(os.path.abspath(__file__))
print(f"Script directory: {script_dir}")
csv_path = os.path.join(script_dir, "porcentajes.csv")
print(f"CSV Path: {csv_path}")
if os.path.exists(csv_path):
    print("CSV file exists!")
    with open(csv_path, 'r') as f:
        print(f"CSV Content (first line): {f.readline().strip()}")
else:
    print("CSV file NOT found!")

try:
    import requests
    print("requests installed")
    from bs4 import BeautifulSoup
    print("bs4 installed")
except ImportError as e:
    print(f"Import Error: {e}")
