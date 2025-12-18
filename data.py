import pandas as pd
from sqlalchemy import create_engine

# 1. Define Connection Parameters
# These details are provided in the assignment documentation
DB_USER = "datascientist"  # [cite: 15]
DB_PASSWORD = "47eyYBLT0laW5j9U24Uuy8gLcrN"  # [cite: 16]
DB_HOST = "branchhomeworkdb.cv8nj4hg6yra.ap-south-1.rds.amazonaws.com"  # 
DB_PORT = "5432"  # 
DB_NAME = "branchdsproject2025"  # [cite: 18]

# 2. Create the SQLAlchemy Engine
# The connection string format is postgresql://username:password@host:port/database
connection_uri = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(connection_uri)

# 3. Pull each table into a Pandas DataFrame
# Use the table names defined in the schema [cite: 20, 21, 23, 26]
try:
    print("Extracting data... please wait.")
    
    # [cite: 20]
    df_train = pd.read_sql("SELECT * FROM loan_outcomes_train", engine)
    df_predict = pd.read_sql("SELECT * FROM loan_outcomes_predict", engine)
    
    # [cite: 21]
    df_gps = pd.read_sql("SELECT * FROM gps", engine)
    
    # [cite: 23]
    df_events = pd.read_sql("SELECT * FROM events", engine)
    
    # [cite: 26]
    df_features = pd.read_sql("SELECT * FROM features", engine)
    
    print("Success! All tables loaded.")

except Exception as e:
    print(f"Error connecting to the database: {e}")

# Example check
print(f"Training data shape: {df_train.shape}")