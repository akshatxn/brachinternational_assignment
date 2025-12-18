# config.py
DB_CONFIG = {
    "host": "branchhomeworkdb.cv8nj4hg6yra.ap-south-1.rds.amazonaws.com",
    "port": 5432,
    "user": "datascientist",
    "password": "47eyYBLT0laW5j9U24Uuy8gLcrN",
    "database": "branchdsproject2025"
}

# The connection URI for SQLAlchemy
DB_URI = f"postgresql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"