import sqlite3
import pandas as pd
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
from sqlagent.constants import DB_PATH, CSV_PATH

# Create/connect to the database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Read the CSV file
csv_path = CSV_PATH
df = pd.read_csv(csv_path)

# Create the table
create_table_query = '''
CREATE TABLE IF NOT EXISTS cases (
    case_id TEXT PRIMARY KEY,
    region TEXT,
    company TEXT,
    operating_area TEXT,
    form_name TEXT,
    facility_type TEXT,
    awareness_method TEXT,
    work_status TEXT,
    created_by TEXT,
    structure_type TEXT,
    project_no TEXT,
    created_date TEXT,
    submitted_date TEXT,
    assigned_to TEXT,
    completed_by TEXT,
    latitude REAL,
    longitude REAL
)
'''

cursor.execute(create_table_query)

# Import the data
df.to_sql('cases', conn, if_exists='replace', index=False)

# Commit and close
conn.commit()
conn.close()

print("Database created and data imported successfully!") 