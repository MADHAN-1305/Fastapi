from database import Base
from sqlalchemy import Column,Integer,String
class Users(Base):
    __tablename__="users"
    id=Column(Integer)
    name=Column(String(100))