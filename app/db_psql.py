"""
@FileName：db_psql.py
@Description：PostgreSQL 数据库连接和会话管理
@Author：fjm
@Time：2026/3/22 22:46
"""
from sqlalchemy.orm import Session
from app.config import settings
from app.database import create_db_engine, create_session_factory, get_db_session

psql_engine = create_db_engine(settings.psql_url, echo=settings.database_echo)
PSQLSessionFactory = create_session_factory(psql_engine)


def get_psql_db() -> Session:
    """获取 PostgreSQL 数据库会话"""
    return get_db_session(PSQLSessionFactory)