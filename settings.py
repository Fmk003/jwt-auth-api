"""数据库配置：敏感信息从 .env 读取，不写死在代码里"""
import os
from pathlib import Path
from typing import Dict
from dotenv import load_dotenv

# 按这个文件所在目录找 .env，不管从哪个工作目录启动都能读到
load_dotenv(Path(__file__).parent / ".env")

TORTOISE_ORM: Dict = {
    "connections": {
        # 从 .env 读取，没有配置就直接报错，避免明文密码进代码
        "default": os.getenv("DATABASE_URL"),
    },
    "apps": {
        "models": {
            "models": ["project_one.models", "aerich.models"],
            "default_connection": "default",
        }
    },
    "use_tz": False,
    "timezone": "UTC",
}
