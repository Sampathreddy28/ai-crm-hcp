from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

USERNAME = "root"
PASSWORD = "Sampath%4028"   # ✅ encoded
HOST = "localhost"
PORT = "3306"
DATABASE = "crm_db"

DATABASE_URL = f"mysql+pymysql://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()