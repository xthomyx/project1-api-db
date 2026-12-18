#Pydantic is used to validate date
from pydantic import BaseModel, Field
from typing import Optional


class CompanyCreate(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=100
    )

    country: str

    sector: str

    revenue: Optional[float] = Field(
        default=None,
        ge=0
    )

    ebitda: Optional[float] = None

    employees: Optional[int] = None

    website : Optional[str] = None


class CompanyUpdate(BaseModel):

    name: Optional[str] = None

    country: Optional[str] = None

    sector: Optional[str] = None

    revenue: Optional[float] = Field(
        default=None,
        ge=0
    )

    ebitda: Optional[float] = None

    employees: Optional[int] = None

    website : Optional[str] = None