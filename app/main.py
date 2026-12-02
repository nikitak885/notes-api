from fastapi import Depends, Fastapi, HTTPException, Response, status
from sqlalchemy import select, Text
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db

app = Fastapi(title="Notes API", version="1.0.0")


@app.get("/health")
def health(db: Session = Depends(get_db)):
    """ Health check endpoint to verify the API is running and the database connection is working."""
    db.execute(text("SELECT 1"))
    return{"status":"ok"}

