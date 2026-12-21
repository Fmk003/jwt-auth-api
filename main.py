"""
JWT 登录注册示例 —— 完整可运行
运行：在 D:/code/first_py_fastapi 目录下执行 uvicorn project_one.main:app --reload
文档：http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from tortoise.contrib.fastapi import register_tortoise

from project_one.models import User
from project_one.settings import TORTOISE_ORM
from project_one.auth import hash_password, verify_password, create_token, get_current_user
from fastapi_offline import FastAPIOffline
app = FastAPIOffline(title="JWT 登录示例")

register_tortoise(app, config=TORTOISE_ORM, generate_schemas=False, add_exception_handlers=True)


class RegisterIn(BaseModel):
    username: str
    password: str


class LoginIn(BaseModel):
    username: str
    password: str


@app.post("/register", status_code=201)
async def register(data: RegisterIn):
    if await User.get_or_none(username=data.username):
        raise HTTPException(status_code=400, detail="用户名已存在")
    await User.create(username=data.username, password_hash=hash_password(data.password))
    return {"message": "注册成功"}


@app.post("/login")
async def login(data: LoginIn):
    user = await User.get_or_none(username=data.username)
    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    return {"access_token": create_token({"sub": user.username}), "token_type": "bearer"}


@app.get("/me")
async def me(current_user: str = Depends(get_current_user)):
    return {"当前登录用户": current_user}


@app.get("/public")
async def public():
    return {"message": "公开接口，不需要登录"}
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("project_one.main:app", host="127.0.0.1", port=8000, reload=True)