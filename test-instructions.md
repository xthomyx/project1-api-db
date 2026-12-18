Assignment 1 — Company Management API
Required

Scenario

You are developing the backend of an investment platform. An investment analyst needs to create, retrieve, update and delete companies.

Your application must implement the following endpoints:
Method	Endpoint	Function
POST	/companies	Create company 
GET	/companies	Retrieve all companies DONE
GET	/companies/{id}	Retrieve one company DONE
PATCH	/companies/{id}	Update company
DELETE	/companies/{id}	Delete company
Company data model

Required fields:
- name: string
- country: string
- sector: string
Optional fields:
- revenue: float
- ebitda: float
- employees: integer
- website: optional string
Technical requirements
- FastAPI for the API.
- Pydantic for validation.
- PostgreSQL for persistence.
- SQLAlchemy for database interactions.
- Pytest for testing.
- Appropriate HTTP status codes.
- A modular project structure.
Additional challenge

Implement an endpoint:

GET /companies/{id}/financial-summary DONE

It should return:
- EBITDA margin.
- Revenue per employee.
- A warning if revenue or EBITDA is missing.
- A warning if the company has zero employees.
Do not use an LLM for these calculations. Implement them using Python.

How I will evaluate your work
Criterion	Weight
API functionality	20%
Data validation	15%
Database design	20%
Software architecture	15%
Error handling	10%
Testing	10%
Code quality	10%
The objective is not merely to make the application work. It is to make it understandable, robust and maintainable.