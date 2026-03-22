"""
@FileName：config.py
@Description：配置文件，管理环境变量和数据库连接
@Author：fjm
@Time：2026/3/22 22:40
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    mysql_url: str
    psql_url: str
    database_echo: bool = True

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()