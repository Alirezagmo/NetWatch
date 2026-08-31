from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

database_url = "sqlite:///netwatch.db"

engine = create_engine(
    database_url,
    echo=False,
    future=True
)

Sessionlocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

Base = declarative_base()