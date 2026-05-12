import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()
#Configuration 

# Paramètres PostygreSQL Réseau 
DB_USER = os.getenv('DB_USER')
DB_PASS = os.getenv('DB_PASS')  
DB_HOST = os.getenv('DB_HOST')
DB_PORT = os.getenv('DB_PORT')
DB_NAME = os.getenv('DB_NAME')
DB_NAME2 = os.getenv('DB_NAME2')


# Paramètres PostgreSQL localhost
PG_USER = os.getenv('PG_USER')
PG_PASS = os.getenv('PG_PASS')
PG_HOST = os.getenv('PG_HOST')
PG_PORT = os.getenv('PG_PORT')
PG_DB   = os.getenv('PG_DB')

# Initialisation des moteurs 

# Connexion PostgreSQL via le réseau 
db_url1 = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
db_engine = create_engine(db_url1)

db_url2 = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME2}"
db_engine2 = create_engine(db_url2)

# Connexion PostgreSQL localhost
pg_url = f"postgresql://{PG_USER}:{PG_PASS}@{PG_HOST}:{PG_PORT}/{PG_DB}"
pg_engine = create_engine(pg_url)

def migrer_table(nom_table, limite=10000):
    print(f"Extraction des {limite} lignes de la table {nom_table}...")
    
    try:
        # Extraction (PostgreSQL)
        print(nom_table)
        requete = text(f'SELECT * FROM "{nom_table}" LIMIT {limite}')

        if nom_table == 'API_CLIENT':
            with db_engine2.connect() as conn:
                df = pd.read_sql(requete, conn)
        elif nom_table == 'DETAILS_FACTURATION_V2':
            with db_engine.connect() as conn:
                df = pd.read_sql(requete, conn)
        else:
            print(f"Table {nom_table} non reconnue.")
            return
        
        if df.empty:
            print(f"La table {nom_table} est vide.")
            return

        # on convertit les colonnes en minuscules pour Postgres
        df.columns = [c.lower() for c in df.columns]
        
        with pg_engine.connect() as conn:
            if nom_table.lower() == 'api_client':
                df.to_sql("client", conn, if_exists='replace', index=False)
                conn.commit()
            else:
                df.to_sql("facturation", conn, if_exists='replace', index=False)
                conn.commit()
            
           
        print(f"Succès : {len(df)} lignes insérées dans Postgres.")
        print("\nMigration terminée avec succès.")

    except Exception as e:
        print(f"Erreur sur {nom_table} : {e}")

# Exécution 

tables = ['API_CLIENT', 'DETAILS_FACTURATION_V2']

for t in tables:
    migrer_table(t)

