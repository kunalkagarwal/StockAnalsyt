from fastapi import APIRouter, HTTPException
from passlib.hash import bcrypt
from ..db import add_user, find_user_by_login

router = APIRouter()

@router.post('/register')
async def register(payload: dict):
    if find_user_by_login(payload['login']):
        raise HTTPException(400, 'user exists')
    hashed = bcrypt.hash(payload['password'])
    user = {"login": payload['login'], "password": hashed, "role": payload.get('role','investor')}
    add_user(user)
    return {"status":"ok"}

@router.post('/login')
async def login(payload: dict):
    user = find_user_by_login(payload['login'])
    if not user or not bcrypt.verify(payload['password'], user['password']):
        raise HTTPException(401, 'invalid')
    # For simplicity we return user object (in prod, return JWT)
    return {"login": user['login'], "role": user['role']}