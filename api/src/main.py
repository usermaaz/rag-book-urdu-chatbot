from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from . import models, schemas, crud, rag
from .dependencies import engine, get_db
import uuid

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = [
    "http://localhost",
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "ok", "message": "RAG Chatbot API (Base Implementation)"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/api/v1/chat")
def chat(
    chat_input: schemas.ChatMessageCreate,
    db: Session = Depends(get_db),
):
    # 1. Save user's message
    db_user_message = crud.create_chat_message(db, message_content=chat_input.query, sender="user", session_id=chat_input.session_id)

    # 2. Get relevant chunks
    collection_name = "usermaaz-github-io-humanoid-robotics-book-1"
    context_chunks = rag.get_relevant_chunks(
        chat_input.query, collection_name, selected_text=chat_input.selected_text
    )

    # 3. Generate answer
    answer_text = rag.generate_answer(
        chat_input.query, context_chunks, from_selected_text=bool(chat_input.selected_text)
    )

    # 4. Save bot's message
    db_bot_message = crud.create_chat_message(db, message_content=answer_text, sender="bot", session_id=chat_input.session_id)

    return JSONResponse(content={"answer": answer_text, "session_id": chat_input.session_id})
