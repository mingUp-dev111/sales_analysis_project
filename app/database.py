"""
@FileName：database.py
@Description：通用数据库工具函数
@Author：fjm
@Time：2026/3/22 22:46
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator


def create_db_engine(database_url: str, echo: bool = False):
    """创建数据库引擎"""
    return create_engine(database_url, echo=echo, pool_pre_ping=True)


def create_session_factory(engine) -> sessionmaker:
    """创建会话工厂"""
    return sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db_session(session_factory) -> Generator[Session, None, None]:
    """获取数据库会话的依赖函数"""
    db = session_factory()
    try:
        yield db
    finally:
        db.close()