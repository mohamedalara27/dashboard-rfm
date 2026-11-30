import os 
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

load_dotenv()
mot_de_passe = os.getenv("MYSQL_PASSWORD")

if mot_de_passe is None:
    raise SystemExit("Mot de passe introuvable.")

adresse = URL.create(
    "mysql+pymysql",
    username="root",
    password=mot_de_passe,
    host="127.0.0.1",
    port=3306,
    database="ecommerce",
    query={"charset": "utf8mb4"}
)

engine = create_engine(adresse)