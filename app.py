from fastapi import FastAPI,Depends,Request,HTTPException,status # type: ignore
from typing import List
from sqlalchemy.orm import Session # type: ignore
from db import SessionLocal,engine
from models import *
from pydantic import BaseModel # type: ignore
from schema import *
from bcrypt import hashpw, checkpw,  gensalt# type: ignore



def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


app=FastAPI()
Base.metadata.create_all(bind=engine)

@app.get("/get_user")
async def getUser(db: Session=Depends(get_db)):
    return db.query(User).all()


@app.post("/post_user", response_model=UserOut)
async def postUser(create: UserCreate, db: Session = Depends(get_db)):
    hashed_password = hashpw(create.password.encode('utf-8'), gensalt())
    new_user = User(
        name=create.name,
        email=create.email,
        password=hashed_password.decode('utf-8')  # store as string
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.post("/post_user", response_model=UserOut)
async def postUser(create: UserCreate, db: Session = Depends(get_db)):
    hashed_password = hashpw(create.password.encode('utf-8'), gensalt())
    new_user = User(
        name=create.name,
        email=create.email,
        password=hashed_password.decode('utf-8')  # store as string
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.patch("/patch_user/{id}")
async def patchUser(id: int, partial: UserUpdate, db: Session = Depends(get_db)):
    data = db.query(User).get(id)
    data.name = partial.name or data.name
    data.email = partial.email or data.email
    if partial.password:
        hashed_password = hashpw(partial.password.encode('utf-8'), gensalt())
        data.password = hashed_password.decode('utf-8')
    db.commit()
    db.refresh(data)
    print(partial)
    return "data updated"


@app.delete("/delete_user/{id}")
async def deleteUser(id:int,db: Session= Depends(get_db)):
    data=db.query(User).get(id)
    db.delete(data)
    db.commit()
    return data

@app.post("/login")
async def login(login: UserCreate, db: Session = Depends(get_db)):
    isUser = db.query(User).filter(User.email == login.email).first()
    if not isUser:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

    if not checkpw(login.password.encode('utf-8'), isUser.password.encode('utf-8')):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    
    return {"message": "Login successful"}
