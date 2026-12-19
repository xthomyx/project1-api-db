#The goal of this file is to see what the data looks like (classes, __tablena;e__, columns)

from sqlalchemy import String, Float, Integer
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Company(Base):
    #Inherits from a basic database ==> this class represents a database table

    __tablename__ = "companies"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    country: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    sector: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    revenue: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    ebitda: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    employees: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    website: Mapped[str | None] = mapped_column(
        String,
        nullable=True
    )

    def get_financial_summary(self):
        summary = {
            "company_id" : self.id,
            "company_name" : self.name,
            "ebitda_margin" : None,
            "revenue_per_employee" : None,
            "warnings" : []
        }
        if self.revenue is not None and self.revenue != 0 and self.ebitda is not None :
            summary["ebitda_margin"] = self.ebitda / self.revenue
        else:
            summary["warnings"].append("Unable to compute EBITDA margin")
        if self.employees is not None and self.employees != 0 and self.revenue is not None :
            summary["revenue_per_employee"] = self.revenue / self.employees
        else:
            summary["warnings"].append("Unable to compute revenue per employee")
        return summary


# We could create an object, ready to be stored as a DB but not stored yet :
#company = Company(
#    name="GreenTech Energy",
#    country="France",
#    sector="Renewable Energy",
#    revenue=125_000_000,
#    ebitda=18_500_000
#)
#To store it, we need a session (see database.py)