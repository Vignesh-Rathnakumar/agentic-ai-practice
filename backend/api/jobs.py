from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import List
from workers.ingest_worker import fanout_leads
from core.database import get_db, SessionLocal, Job, Lead
from sqlalchemy.orm import Session

router = APIRouter()

class LeadInput(BaseModel):
    company: str
    website: str = ""
    contact: str = ""

class JobRequest(BaseModel):
    leads: List[LeadInput]

@router.post("/submit")
def submit_job(request: JobRequest):
    payload = {"leads": [l.dict() for l in request.leads]}
    result  = fanout_leads.delay(payload)
    return {"task_id": result.id, "leads_count": len(request.leads)}

@router.get("/{job_id}")
def get_job(job_id: str, db: Session = Depends(get_db)):
    job   = db.query(Job).filter(Job.id == job_id).first()
    leads = db.query(Lead).filter(Lead.job_id == job_id).all()
    return {
        "job": job,
        "leads": leads,
    }

@router.get("/")
def list_jobs(db: Session = Depends(get_db)):
    return db.query(Job).order_by(Job.created_at.desc()).limit(20).all()
