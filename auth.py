"""
JWT 登录鉴权模块 —— 工具箱
密码加密、token 生成与验证都在这里
"""
import os
from datetime import datetime, timedelta
from typing import Optional

from dotenv import load_dotenv
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

# ---------- 配置 ----------
load_dotenv()  # 读 .env
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-me")  # 签名密钥，从 .env 读
ALGORITHM = "HS256"                                           # 加密算法
EXPIRE_MINUTES = 30                                           # token 有效期 30 分钟

# bcrypt 加密工具：把明文密码变成不可逆的哈希
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2PasswordBearer：告诉 FastAPI "token 从请求头的 Authorization: Bearer xxx 里取"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# ---------- 密码相关 ----------
def hash_password(password: str) -> str:
    """注册时调用：明文密码 → 哈希（不可逆，数据库只存哈希）"""
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    """登录时调用：用户输入的明文 和 数据库里的哈希 对比"""
    return pwd_context.verify(plain, hashed)


# ---------- token 相关 ----------
def create_token(data: dict) -> str:
    """登录成功后调用：生成 token"""
    to_encode = data.copy()                                    # 别改原字典
    expire = datetime.utcnow() + timedelta(minutes=EXPIRE_MINUTES)
    to_encode.update({"exp": expire})                          # exp 是过期时间，JWT 标准字段
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str) -> Optional[dict]:
    """验证 token：过期或签名不对返回 None"""
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None


# ---------- 依赖函数：保护接口用 ----------
async def get_current_user(token: str = Depends(oauth2_scheme)) -> str:
    """
    挂到需要保护的接口上：
    - 没带 token → 401
    - token 无效/过期 → 401
    - 通过 → 返回用户名（就是创建 token 时塞进去的 sub）
    """
    payload = decode_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="token 无效或已过期",
            headers={"WWW-Authenticate": "Bearer"},
        )
    username: str = payload.get("sub")
    if not username:
        raise HTTPException(status_code=401, detail="token 里没有用户信息")
    return username
