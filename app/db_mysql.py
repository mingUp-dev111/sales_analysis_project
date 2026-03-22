"""
@FileName：db_mysql.py
@Description：MySQL 数据库连接和会话管理
@Author：fjm
@Time：2026/3/22 22:46
"""
from sqlalchemy.orm import Session
from app.config import settings
from app.database import create_db_engine, create_session_factory, get_db_session

mysql_engine = create_db_engine(settings.mysql_url, echo=settings.database_echo)
MySQLSessionFactory = create_session_factory(mysql_engine)


def get_mysql_db() -> Session:
    """获取 MySQL 数据库会话"""
    return get_db_session(MySQLSessionFactory)