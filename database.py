

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a99c1ba441514226a6d6d60c3851eac5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njc0Nzk1NjQsInAiOnsicm9hIjp7Im5zIjpbIjllNDVjNWUzLTlmZDYtNDdjOS04ODA2LTgxNWJlMmYxYzYzZSJdfSwicnciOnsibnMiOlsiOWU0NWM1ZTMtOWZkNi00N2M5LTg4MDYtODE1YmUyZjFjNjNlIl19fSwicmlkIjoiYWEwNjA4ZmQtNDA5Yi00ZThlLTliMzUtODk5OWRkOWE4NmYzIn0._0lvbBCU8a1xYqtb6zdwDztKhwnsHdDRI_QUsPeBwSz0IrKywNQKeQDYGiMZTN6HoB9M51-PApxhv5khyiizAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

