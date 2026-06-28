from fastapi import APIRouter , Depends
from typing import Annotated
from app.database.schema.user_schema import UserSchema
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.model.auth import Register , Login
from fastapi.responses import JSONResponse
from app.routing.helper import hashpassword, verifyPassword , createAccessToken
from app.routing.dependencies import authenicate_user

router = APIRouter(prefix="/auth")

@router.post("/login")
def login(data: Login, db: Annotated[Session, Depends(get_db)]):
    user = db.query(UserSchema).filter(UserSchema.email == data.email).first()
    if not user or not verifyPassword(data.password, user.password):
        return JSONResponse({"message": "Invalid email or password"}, status_code=401)

    payload = {"id": user.id, "name": user.name, "email": user.email}

    token = createAccessToken(payload)
    payload["access_token"] = "Bearer " + token

    return {"message": "Login successful", "data": payload}

@router.post("/register")
def register(data : Register , db: Annotated[Session , Depends(get_db)]):
    # check if user with the same email already ecists
    exisiting_user = db.query(UserSchema).filter(UserSchema.email == data.email).first()
    if exisiting_user:
        return JSONResponse({"message" : "user with this email alreasy exists"} , status_code=400)
    
    # create new user 
    new_user = UserSchema(
        name = data.name,
        email = data.email,
        password = hashpassword(
            data.password
        )

    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message" : "user registered sussefully" , "user" : new_user}