#The goal of this file is to know WHERE the database is, and how to get a session


from sqlalchemy import create_engine
from sqlalchemy.orm import (
    DeclarativeBase,
    sessionmaker
)
from sqlalchemy.orm import Session

#Surement ici que tu mettrais un lien pour une database AWS
DATABASE_URL = (
    "postgresql+psycopg://thomas"
    "@localhost:5432/project1-api-db"
)
#I first needed to create a database through the terminal via PostgreSQL
# createdb -U thomas project1-api-db
#You can see the existing databases using : psql -U thomas -l : this connects to PstgreSQL
#To see the table from the database : psql -U thomas -d project1-api-db -c "\dt" : this list the tables

engine = create_engine(DATABASE_URL)

#A session represents a unit of interaction with the database.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


class Base(DeclarativeBase):
    pass

def get_db():

    db = SessionLocal() #Opens a database session

    try:
        yield db #Gives the session to FastAPI
    #The yield allows FastAPI to use the database session during the request and close it afterwards

    finally: #Executes cleanup after the request
        db.close()