from fastapi import APIRouter, Depends, HTTPException
from app.schemas import PatientCreate, PatientResponse, PatientSummary
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Patient

router = APIRouter(prefix="/patients", tags=["patients"])


@router.post("/", status_code=201, response_model=PatientResponse)
def register_patient(data: PatientCreate, db: Session = Depends(get_db)) -> PatientResponse:
    existing = db.execute(select(Patient).where(Patient.mrn == data.mrn)).scalar_one_or_none()
    
    if existing is not None:
        raise HTTPException(status_code=409, detail=f"Patient with MRN {data.mrn} is already registered")
    
    
    patient = Patient(**data.model_dump())
    
    try:
        db.add(patient)
        db.commit()
        db.refresh(patient)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail=f"Patient with MRN {data.mrn} is already registered")
    
    return PatientResponse.model_validate(patient, from_attributes=True)

@router.get("/{mrn}", response_model=PatientResponse)
def get_patient(mrn : str, db: Session = Depends(get_db)) -> PatientResponse:
    existing = db.execute(select(Patient).where(Patient.mrn == mrn)).scalar_one_or_none()
    
    
    if existing is None:
        raise HTTPException(status_code=404, detail=f"Patient with MRN {mrn} not found")
    return PatientResponse.model_validate(existing, from_attributes=True)

@router.get("/", response_model=list[PatientSummary])
def list_patients(db: Session = Depends(get_db)) -> list[PatientSummary]:
    patients = db.execute(select(Patient)).scalars().all()
    return [PatientSummary.model_validate(patient, from_attributes=True) for patient in patients]