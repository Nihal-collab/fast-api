from sqlalchemy import Column,Integer,String # type: ignore
from db import Base

class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(50),unique=True)
    email=Column(String(50),unique=True)
    password=Column(String,unique=True)

# class Student(Base):
#     __tablename__="student"
#     id=Column(Integer,primary_key=True,index=True)
#     name=Column(String(50),index=True)
