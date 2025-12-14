from pydantic import BaseModel, EmailStr
import uuid
import datetime
from typing import Optional, List

class ChatMessageBase(BaseModel):
    content: str
    sender: str
    selected_text: Optional[str] = None

class ChatMessageCreate(ChatMessageBase):
    pass

class ChatMessage(ChatMessageBase):
    id: uuid.UUID
    session_id: uuid.UUID
    created_at: datetime.datetime
    metadata: Optional[dict]

    class Config:
        orm_mode = True

class ChatSessionBase(BaseModel):
    user_id: uuid.UUID

class ChatSessionCreate(ChatSessionBase):
    pass

class ChatSession(ChatSessionBase):
    id: uuid.UUID
    created_at: datetime.datetime
    chat_messages: List[ChatMessage] = []

    class Config:
        orm_mode = True

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: uuid.UUID
    created_at: datetime.datetime
    chat_sessions: List[ChatSession] = []

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None
