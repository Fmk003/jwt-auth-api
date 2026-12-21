"""JWT 项目的数据模型"""
from tortoise.models import Model
from tortoise import fields


class User(Model):
    id = fields.IntField(pk=True)
    username = fields.CharField(max_length=50, unique=True)
    password_hash = fields.CharField(max_length=200)  # 只存加密后的密码

    class Meta:
        table = "jwt_users"
