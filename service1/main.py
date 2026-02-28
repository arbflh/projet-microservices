from fastapi import FastAPI
from sqlalchemy import create_engine, Column, String, Integer
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import json

app = FastAPI()

# Base de données en mémoire
DATABASE_URL = "sqlite:///./scans.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)

class ScanResult(Base):
    __tablename__ = "scans"
    id = Column(Integer, primary_key=True, index=True)
    target = Column(String)
    result = Column(String)

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Service 1 - Security Scanner is running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/scan/{target}")
def scan(target: str):
    db = SessionLocal()
    vulns = [
        {"id": "CVE-2021-001", "severity": "HIGH", "description": "SQL Injection"},
        {"id": "CVE-2021-002", "severity": "MEDIUM", "description": "XSS detected"},
    ]
    result = {"target": target, "vulnerabilities": vulns, "status": "scan complete"}
    db.add(ScanResult(target=target, result=json.dumps(result)))
    db.commit()
    db.close()
    return result

@app.get("/history")
def history():
    db = SessionLocal()
    scans = db.query(ScanResult).all()
    db.close()
    return [{"id": s.id, "target": s.target, "result": json.loads(s.result)} for s in scans]

