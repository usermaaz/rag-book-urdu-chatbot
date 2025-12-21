from pydantic import BaseModel
import datetime
from typing import Optional

class ChatMessageCreate(BaseModel):
    query: str
    session_id: str
    selected_text: Optional[str] = None

class ChatMessage(BaseModel):
    id: int
    query: str # Changed from content to query
    sender: str
    session_id: str
    selected_text: Optional[str] = None
    timestamp: datetime.datetime

    class Config:
        orm_mode = True

class ChatResponse(BaseModel):
    answer: str
    session_id: str
