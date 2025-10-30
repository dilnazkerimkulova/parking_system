import json
import os
from config import DATA_FILE



def load_data():
    if not os.path.exists(DATA_FILE):
        return{}
    with open(DATA_FILE)