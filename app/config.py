"""
@FileName：config.py
@Description：配置文件，管理环境变量和数据库连接
@Author：fjm
@Time：2026/3/22 22:40
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    mysql_url: str = "mysql+pymysql://root:FJM%40fjm200017@localhost:3306/mingdaily"
    psql_url: str = "postgresql://STL:stl123456@localhost:5432/postgres"
    database_echo: bool = True

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()