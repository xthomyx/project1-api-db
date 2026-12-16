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


# We could create an object, ready to be stored as a DB but not stored yet :
#company = Company(
#    name="GreenTech Energy",
#    country="France",
#    sector="Renewable Energy",
#    revenue=125_000_000,
#    ebitda=18_500_000
#)
#To store it, we need a session (see database.py)