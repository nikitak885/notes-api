from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict

class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str | None = None 

class NoteOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    content: str | None = None
    created_at: datetime

