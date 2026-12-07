import json
from pathlib import Path
from config import JSON_PATH


database = JSON_PATH

def load_data():
    if Path(database).exists():
        with open(database, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(database, "w") as f:
        json.dump(data, f,indent=4)

