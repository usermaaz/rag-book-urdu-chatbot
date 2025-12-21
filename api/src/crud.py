from sqlalchemy.orm import Session
from . import models

def create_chat_message(db: Session, query: str, sender: str, session_id: str):
    db_message = models.ChatMessage(content=query, sender=sender, session_id=session_id)
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message
