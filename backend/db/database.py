from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker #creates a session that we can interact with databse engine
from sqlalchemy.ext.declarative import declarative_base  # a base class ,in which every class have to inherit from

from core.config import settings
engine= create_engine(
  settings.DATABASE_URL,

 )

SessionLocal=sessionmaker(autocommit=False,autoflush = False , bind=engine)
Base= declarative_base() #our model will inherit from this base class and then can use all property of orm 

#this fun. give us access to database session. enusre we dont have multiple sessions open up at once
def get_db():
    db=SessionLocal()
    try: yield db
    finally: db.close()


def create_tables():
    Base.metadata.create_all(bind=engine)    