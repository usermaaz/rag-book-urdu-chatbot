from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, schemas, crud, rag
from .dependencies import engine, get_db
import uuid

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "ok", "message": "RAG Chatbot API (Base Implementation)"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/api/v1/chat", response_model=schemas.ChatMessage)
def chat(
    chat_input: schemas.ChatMessageCreate,
    db: Session = Depends(get_db),
):
    # 1. Save user's message
    db_user_message = crud.create_chat_message(db, message=chat_input)

    # 2. Get relevant chunks
    collection_name = "usermaaz-github-io-humanoid-robotics-book-1"
    context_chunks = rag.get_relevant_chunks(
        chat_input.content, collection_name, selected_text=chat_input.selected_text
    )

    # 3. Generate answer
    answer_text = rag.generate_answer(
        chat_input.content, context_chunks, from_selected_text=bool(chat_input.selected_text)
    )

    # 4. Save bot's message
    bot_message = schemas.ChatMessageCreate(content=answer_text, sender="bot", session_id=chat_input.session_id)
    db_bot_message = crud.create_chat_message(db, message=bot_message)

    return db_bot_message
