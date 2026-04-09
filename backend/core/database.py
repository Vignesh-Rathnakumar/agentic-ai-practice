from sqlalchemy import create_engine, Column, String, Float, Boolean, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from core.config import settings
import uuid

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Job(Base):
    __tablename__ = "jobs"
    id         = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    status     = Column(String, default="pending")
    total      = Column(Float, default=0)
    completed  = Column(Float, default=0)
    failed     = Column(Float, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

class Lead(Base):
    __tablename__ = "leads"
    id           = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    job_id       = Column(String)
    company      = Column(String)
    status       = Column(String, default="pending")
    score        = Column(Float, nullable=True)
    email_draft  = Column(Text, nullable=True)
    error        = Column(Text, nullable=True)
    created_at   = Column(DateTime, default=datetime.utcnow)

class Email(Base):
    __tablename__ = "emails"
    id         = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    lead_id    = Column(String)
    job_id     = Column(String)
    subject    = Column(String)
    body       = Column(Text)
    sent       = Column(Boolean, default=False)
    approved   = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_job(job_id: str, total: int, status: str = "running"):
    db = SessionLocal()
    job = Job(id=job_id, total=total, status=status)
    db.add(job)
    db.commit()
    db.close()
    return job_id

def create_leads_batch(job_id: str, leads: list) -> list:
    db = SessionLocal()
    ids = []
    for lead in leads:
        lead_id = str(uuid.uuid4())
        db.add(Lead(id=lead_id, job_id=job_id, company=lead.get("company", "")))
        ids.append(lead_id)
    db.commit()
    db.close()
    return ids

def update_lead_status(lead_id: str, status: str, result: dict = None, error: str = None):
    db = SessionLocal()
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if lead:
        lead.status = status
        if error:
            lead.error = error
        if result:
            lead.email_draft = result.get("email_draft")
            lead.score       = result.get("score")
    db.commit()
    db.close()
