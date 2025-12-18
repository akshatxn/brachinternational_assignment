# data_loader.py
import pandas as pd
from sqlalchemy import create_engine
from config import DB_URI

class DataLoader:
    def __init__(self):
        self.engine = create_engine(DB_URI)

    def load_table(self, table_name):
        print(f"Loading {table_name}...")
        return pd.read_sql(f"SELECT * FROM {table_name}", self.engine)

    def get_all_data(self):
        return {
            "train": self.load_table("loan_outcomes_train"),
            "predict": self.load_table("loan_outcomes_predict"),
            "gps": self.load_table("gps"),
            "events": self.load_table("events"),
            "features": self.load_table("features")
        }