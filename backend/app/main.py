from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .db.session import engine, get_db, Base
from .api import auth, customers, programs, messages, chat
from .core.config import settings

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Travel Agent API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(customers.router, prefix="/api/customers", tags=["Customers"])
app.include_router(programs.router, prefix="/api/programs", tags=["Programs"])
app.include_router(messages.router, prefix="/api/messages", tags=["Messages"])
app.include_router(chat.router, prefix="/api/chat", tags=["Chat"])


@app.get("/")
def root():
    return {"message": "AI Travel Agent API is running"}
