import asyncpg
import datetime
import logging
from config import DATABASE_URL

DATABASE_URL = "postgresql://postgres:ggoosshheexx123@localhost:5433/postgres"

async def init_db():
    """Создание таблиц (выполнить один раз через DBeaver или кодом)"""
    conn = await asyncpg.connect(DATABASE_URL)
    await conn.execute('''
        CREATE TABLE IF NOT EXISTS feedback (
            id SERIAL PRIMARY KEY,
            user_id BIGINT NOT NULL,
            text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    await conn.execute('''
        CREATE TABLE IF NOT EXISTS quiz_logs (
            id SERIAL PRIMARY KEY,
            user_id BIGINT NOT NULL,
            result TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    await conn.close()

async def save_feedback(user_id: int, text: str):
    conn = await asyncpg.connect(DATABASE_URL)
    await conn.execute(
        "INSERT INTO feedback (user_id, text) VALUES ($1, $2)",
        user_id, text
    )
    await conn.close()

async def save_quiz_log(user_id: int, result: str):
    conn = await asyncpg.connect(DATABASE_URL)
    await conn.execute(
        "INSERT INTO quiz_logs (user_id, result) VALUES ($1, $2)",
        user_id, result
    )
    await conn.close()

async def get_statistics():
    """Пример: сколько людей прошло викторину (для мониторинга)"""
    conn = await asyncpg.connect(DATABASE_URL)
    count = await conn.fetchval("SELECT COUNT(*) FROM quiz_logs")
    await conn.close()
    return count