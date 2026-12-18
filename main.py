from fastapi import FastAPI, Depends, HTTPException
from models.API_models import CompanyCreate
from models.DB_models import Company
from database import engine, Base, get_db, Session

app = FastAPI(
    title="InvestAI API",
    description="Investment research platform",
    version="1.0.0"
)

#The @ makes app.get a decorator
#A decorator is a function that takes another function as input and returns a new function.
#The function ised as an input is the one placed right below
#So app.get, the method of the app object derived from the FastAPI class, takes root() as an input
#This would be "equivalent" to write app.get("/", root())
@app.get("/")
def root():
    return {"message": "Welcome to InvestAI !!"}

Base.metadata.create_all(bind=engine)

#We send a status_code back to the front-end to confirm that the ressource has been created
@app.post("/companies", status_code=201)
def create_company(
    company: CompanyCreate,
    db: Session = Depends(get_db)
):

    db_company = Company(**company.model_dump())

    db.add(db_company)
    db.commit()
    db.refresh(db_company)

    return db_company


@app.get("/companies")
def get_companies(
    db: Session = Depends(get_db)
):
    return db.query(Company).all()

@app.get("/companies/{company_id}")
def get_companies(
    company_id : int,
    db: Session = Depends(get_db), # provide the connection "go ahed, you can talk to Postgres"
):
    company = db.get(Company, company_id) 
    #Company is a class from DB_model.py ==> which target
    #company_id is the lookup key
    #Session.get(Model, primary_key_value) is SQLAlchemy's purpose-built method for "fetch one row by its primary key"
    if company is None:
        return HTTPException(status_code=404, detail="No company found")
    return company

@app.get("/companies/{company_id}/financial-summary")
def get_companies(
    company_id : int,
    db: Session = Depends(get_db), # provide the connection "go ahed, you can talk to Postgres"
):
    company = db.get(Company, company_id) 
    #Company is a class from DB_model.py ==> which target
    #company_id is the lookup key
    #Session.get(Model, primary_key_value) is SQLAlchemy's purpose-built method for "fetch one row by its primary key"
    if company is None:
        return HTTPException(status_code=404, detail="No company found")
    return company.get_financial_summary()