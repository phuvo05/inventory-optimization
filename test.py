from pathlib import Path
from typing import Optional
print(Path.cwd())

#core setting

DATA_DIR = 'data'
LOGS_DIR = 'logs'
RESULT_DIR = 'results'
VISUALIZATION_DIR = 'visulization'


REQUIRED_DATA_FILE = [
    "sale_data.csv",
    "stores.csv",
    "products.csv",
    "distance_matrix.csv",
    "inventory_data.csv",
    "transport_cost_matrix.csv"
]

# Rule-Based optimization settings
DISTANCE_WEIGHT = 0.4
EXCESS_WEIGHT = 0.3
NEEDED_WEIGHT = 0.3
MAX_TRANSFER_DISTANCE_KM = 500
BASE_TRANSPORT_COST_PER_KM = 100

# Environment configurations
ENVIRONMENTS = {
    "development": {
        "debug": True,
        "ga_population": 30,
        "ga_generations": 20,
        "num_products": 20,
        "sales_days": 90,
    },
    # "production": {
    #     "debug": False,
    #     "ga_population": GA_POPULATION_SIZE,
    #     "ga_generations": GA_GENERATIONS,
    #     "num_products": NUM_PRODUCTS,
    #     "sales_days": SALES_DAYS,
    # },
    "testing": {
        "debug": True,
        "ga_population": 10,
        "ga_generations": 5,
        "num_products": 10,
        "sales_days": 30,
    },
}

#helper func 


def get_data_file_path(filename, data_dir):
    return Path(data_dir)/filename


def get_result_file_path(filename, result_dir):
    return Path(result_dir)/filename

def create_directories(base_path: Optional[Path] = None):
    if not base_path:
        base_path = Path.cwd()

    directories = {
        'data' : base_path / DATA_DIR,
        'results' : base_path / RESULT_DIR,
        'logs' : base_path / LOGS_DIR,
        'visualization' : base_path / VISUALIZATION_DIR
    }
    for path in directories.values():
        path.mkdir(parents=True, exist_ok=True)
    return directories

import numpy as np
import pandas as pd

from src.config import MAX_INVENTORY_DAYS, MIN_INVENTORY_DAYS
    