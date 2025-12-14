from fastapi import FastAPI, Depends, HTTPException, status, Request
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from . import models, schemas, crud, rag
from .dependencies import engine, get_db, get_current_user
from better_auth.jwt import create_access_token
import uuid

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"message": f"An unexpected error occurred: {exc}"},
    )

@app.get("/")
def read_root():
    return {"message": "Welcome to the Integrated RAG Chatbot API"}

@app.post("/api/v1/auth/token", response_model=schemas.Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # This is a simplified example. In a real app, you'd verify the user's password.
    user = crud.get_user_by_email(db, email=form_data.username)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/api/v1/users/me", response_model=schemas.User)
async def read_users_me(current_user: models.User = Depends(get_current_user)):
    return current_user

@app.post("/api/v1/chat", response_model=schemas.ChatMessage)
def chat(
    chat_input: schemas.ChatMessageCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    session_id: uuid.UUID = None,
):
    if session_id is None:
        chat_session = crud.create_chat_session(db, session=schemas.ChatSessionCreate(user_id=current_user.id))
        session_id = chat_session.id
    
    # 1. Save user's message
    crud.create_chat_message(db, message=chat_input, session_id=session_id)

    # 2. Get relevant chunks
    # The collection name should be dynamically generated in a real app
    collection_name = "usermaaz-github-io-humanoid-robotics-book-1"
    context_chunks = rag.get_relevant_chunks(
        chat_input.content, collection_name, selected_text=chat_input.selected_text
    )

    # 3. Generate answer
    answer_text = rag.generate_answer(
        chat_input.content, context_chunks, from_selected_text=bool(chat_input.selected_text)
    )

    # 4. Save bot's message
    bot_message = schemas.ChatMessageCreate(content=answer_text, sender="bot")
    db_bot_message = crud.create_chat_message(db, message=bot_message, session_id=session_id)

    return db_bot_message
