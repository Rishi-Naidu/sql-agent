import os
from pathlib import Path

# Get the sqlagent directory as root
AGENT_ROOT = Path(__file__).parent

# Directory paths
DATA_DIRECTORY = os.path.join(AGENT_ROOT, "data")
DB_DIRECTORY = os.path.join(DATA_DIRECTORY, "db")
DB_PATH = os.path.join(DB_DIRECTORY, "db.sqlite")
CSV_PATH = os.path.join(DATA_DIRECTORY, "Boardwalk_Sample_Data_Generated.csv")

# LLM settings
LLM_MODEL = "gpt-3.5-turbo"
LLM_TEMPERATURE = 0.7


# Ensure directories exist
os.makedirs(DATA_DIRECTORY, exist_ok=True)
os.makedirs(DB_DIRECTORY, exist_ok=True)
