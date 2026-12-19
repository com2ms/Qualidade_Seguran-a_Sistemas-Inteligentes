import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Define e cria automaticamente (caso não exista) a pasta 'banco_de_dados' na raiz de backend/
db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "banco_de_dados")
os.makedirs(db_path, exist_ok=True)

# Define o arquivo SQLite dentro da pasta criada
db_url = f"sqlite:///{os.path.join(db_path, 'acidentes_historico.sqlite3')}"

engine = create_engine(db_url, echo=False)
Session = sessionmaker(bind=engine)
Base = declarative_base()

from model.ocorrencia import OcorrenciaPredita  # noqa: E402, F401

Base.metadata.create_all(engine)
