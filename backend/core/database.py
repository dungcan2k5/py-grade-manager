import ssl
from collections.abc import Generator

import pymysql
from dbutils.pooled_db import PooledDB
from pymysql.cursors import DictCursor

from core.config import settings

_pool: PooledDB | None = None


def _build_db_kwargs() -> dict:
    kwargs: dict = {
        **settings.get_db_params(),
        "charset": "utf8mb4",
        "cursorclass": DictCursor,
        "autocommit": False,
    }
    if settings.DB_SSL:
        kwargs["ssl"] = ssl.create_default_context()
    return kwargs


def get_pool() -> PooledDB:
    global _pool
    if _pool is None:
        _pool = PooledDB(
            creator=pymysql,
            maxconnections=10,
            mincached=2,
            maxcached=5,
            blocking=True,
            ping=1,
            **_build_db_kwargs(),
        )
    return _pool


def close_pool() -> None:
    global _pool
    if _pool is not None:
        _pool.close()
        _pool = None


def get_db() -> Generator[pymysql.connections.Connection, None, None]:
    conn = get_pool().connection()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
