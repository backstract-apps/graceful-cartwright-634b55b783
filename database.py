

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5578e63b0cd54a608dabb458ac539ae1-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQwMDkwMTgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQwYjJkLTU2MDEtN2I4OC1hMmMzLTBlZjZlNDI2MjE4MyJdfSwicnciOnsibnMiOlsiMDE5ZDBiMmQtNTYwMS03Yjg4LWEyYzMtMGVmNmU0MjYyMTgzIl19fSwicmlkIjoiMDc1ZDUxZjEtZDE1Ny00NTliLWI1MjEtYTlkMjE1MGI3MWIwIn0.QI8qulaYOXxN1DIDjYa2M8t5uAk2Xqdy294drs_j2xCkhry7QzigNNpDXZsUOLzgHbrc-ukb8ZJod8mBJ6v7Cw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

