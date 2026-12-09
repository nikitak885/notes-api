from fastapi import Depends, FastAPI, HTTPException, Response, status
from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app.schemas import schemas
from app.models import models
from app.core.database import get_db

app = FastAPI(title="Notes API", version="1.0.0")


@app.get("/health")
def health(db: Session = Depends(get_db)):
    """ Health check endpoint to verify the API is running and the database connection is working."""
    db.execute(text("SELECT 1"))
    return {"status":"ok"}


@app.post("/notes", response_model=schemas.NoteOut, status_code=status.HTTP_201_CREATED)
def create_note(note: schemas.NoteCreate, db: Session = Depends(get_db)):
    """ Create a new note in the database."""
    note = models.Note(title=note.title, content=note.content)
    db.add(note)
    db.commit()
    db.refresh(note)
    return note