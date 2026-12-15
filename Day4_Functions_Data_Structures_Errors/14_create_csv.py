"""Create the practice CSV (slides 35-37)
"""

# ---- Setup (data/functions from an earlier example) ----
# os and Path help us work with files and folders
import os
from pathlib import Path
# Move into this script's own folder
os.chdir(Path(__file__).resolve().parent)   # so data/ is found from any folder

# Create the practice file so this script runs on any computer
from pathlib import Path
# Make the 'data' folder (no error if it already exists)
Path("data").mkdir(exist_ok=True)
# Write the text into the file; \n starts a new line
Path("data/sales.csv").write_text(
    "date,branch,amount\n"
    "2081-06-01,Baneshwor,3600\n"
    "2081-06-01,Lalitpur,5200\n"
    "2081-06-02,Baneshwor,N/A\n"       # the bad row
    "2081-06-02,Lalitpur,2900\n",
    encoding="utf-8")
# Read the file back and show it
print(Path("data/sales.csv").read_text())   # a CSV is just text
