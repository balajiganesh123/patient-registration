from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped
from sqlalchemy import Date, DateTime, String, Integer, func
from datetime import date, datetime

class Base(DeclarativeBase):
    pass

class Patient(Base):
    __tablename__ = "patients"
    
    id : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    mrn : Mapped[str] = mapped_column(String(8), nullable=False, unique=True, index=True)
    first_name : Mapped[str] = mapped_column(String(100), nullable=False)
    last_name : Mapped[str] = mapped_column(String(100), nullable=False)
    date_of_birth : Mapped[date] = mapped_column(Date, nullable=False)
    sex : Mapped[str] = mapped_column(String(10), nullable=False)
    phone : Mapped[str | None] = mapped_column(String(10), nullable=True)
    address_line1 : Mapped[str] = mapped_column(String(200), nullable=False)
    address_line2 : Mapped[str | None] = mapped_column(String(200), nullable=True)
    city : Mapped[str] = mapped_column(String(100), nullable=False)
    state : Mapped[str] = mapped_column(String(2), nullable=False)
    zip_code : Mapped[str] = mapped_column(String(5), nullable=False)
    insurance_member_id : Mapped[str | None] = mapped_column(String, nullable=False)
    emergency_contact_name : Mapped[str | None] = mapped_column(String, nullable=True)
    emergency_contact_phone : Mapped[str | None] = mapped_column(String, nullable=True)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    