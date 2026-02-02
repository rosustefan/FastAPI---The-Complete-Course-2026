from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


# sqlite db
# SQLALCHEMY_DATABASE_URI = "sqlite:///todosapp.db"
# engine = create_engine(
#     SQLALCHEMY_DATABASE_URI, connect_args={"check_same_thread": False}
# )

# postgresql db
SQLALCHEMY_DATABASE_URI = "postgresql://postgres:test1234!@localhost:5434/TodoApplicationDatabase"
engine = create_engine(
    SQLALCHEMY_DATABASE_URI,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
