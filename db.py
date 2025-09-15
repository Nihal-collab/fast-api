from sqlalchemy import create_engine # type: ignore
from sqlalchemy.orm import declarative_base,sessionmaker  # type: ignore

engine=create_engine("postgresql+psycopg2://postgres:nihal0507@localhost/Fastapi")
SessionLocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)
Base=declarative_base()


