from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas import NoteCreate, NoteOut
from app.api.dependencies import get_note_service
from app.services.note_service import NoteService

router = APIRouter(prefix="/api/v1", tags=["notes"])

@router.post("/createnotes", response_model=NoteOut, status_code=status.HTTP_201_CREATED)
def create_note(note: NoteCreate, note_service: NoteService = Depends(get_note_service)):
    return note_service.create_note(note)

@router.get("/readnotes", response_model=List[NoteOut])
def read_notes(note_service: NoteService = Depends(get_note_service)):
    return note_service.get_notes()