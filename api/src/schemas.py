from pydantic import BaseModel
import datetime
from typing import Optional

class ChatMessageBase(BaseModel):
    question: str
    sender: str
    session_id: str
    selected_text: Optional[str] = None

class ChatMessageCreate(ChatMessageBase):
    pass

class ChatMessage(ChatMessageBase):
    id: int
    timestamp: datetime.datetime

    class Config:
        orm_mode = True

class ChatResponse(BaseModel):
    answer: str
    session_id: str
