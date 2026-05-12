import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

# Configuration DB
DB_HOST = os.getenv("PG_HOST")
DB_PORT = os.getenv("PG_PORT")
DB_NAME = os.getenv("PG_DB")
DB_USER = os.getenv("PG_USER")
DB_PASS = os.getenv("PG_PASS")

CSV_PATH = "agence_updated.csv"  

# Connexion à la base PostgreSQL
try:
    engine = create_engine(
        f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )
    print("Connexion PostgreSQL réussie.")
except Exception as e:
    print(f"Erreur connexion DB : {e}")
    exit()


# Chargement du CSV

try:
    df = pd.read_csv(CSV_PATH, sep=",", encoding="utf-8")
    print(f"{len(df)} lignes chargées depuis le CSV.")
except Exception as e:
    print(f"Erreur lecture CSV : {e}")
    exit()

# Normaliser les noms de colonnes
df.columns = [c.lower().strip() for c in df.columns]

# Insertion dans la table agence
try:
    df.to_sql(
        "agence",
        engine,
        if_exists="append",   
        index=False,
        method="multi",       
        chunksize=1000        
    )
    print("Insertion terminée avec succès.")
except Exception as e:
    print(f"Erreur insertion : {e}")