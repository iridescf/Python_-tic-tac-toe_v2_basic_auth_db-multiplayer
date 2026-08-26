from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker, scoped_session
from datasource.model.db import Base
from sqlalchemy.exc import OperationalError
 

engine = create_engine("postgresql://postgres:postgres@localhost:5432/mydb", echo=True)
session_factory = sessionmaker(bind=engine, expire_on_commit=False)
ScopedSessionFactory = scoped_session(session_factory)

def init_db() -> None:
    try:
        ScopedSessionFactory.execute(text("SELECT 1"))
        Base.metadata.create_all(bind=engine)  
    except OperationalError as e:
        print(f"Database connection error: {e}")
        exit(1)
