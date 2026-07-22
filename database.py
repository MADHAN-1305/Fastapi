from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
DATABASE_URL = "mysql+pymysql://root:Madhan13@localhost:3306/mad"
engine=create_engine(DATABASE_URL)
Sessionnal=sessionmaker(bind=engine)
Base=declarative_base()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
       /* db.close() 