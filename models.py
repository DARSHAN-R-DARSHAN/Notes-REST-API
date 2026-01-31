from pydantic import BaseModel
from datetime import datetime

class Note(BaseModel):
    title: str
    content: str

class NoteResponse(Note):
    id: int
    created_at: datetime
