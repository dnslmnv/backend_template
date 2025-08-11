import asyncio
import logging
from time import sleep

from src.database import async_session_maker_null_pool
from src.tasks.celery_app import celery_instance
from src.utils.db_manager import DBManager


@celery_instance.task
def test_task():
    sleep(5)
    logging.info("Селери задача отработала")


async def get_all_examples_helper():
    async with DBManager(session_factory=async_session_maker_null_pool) as db:
        examples = await db.examples.get_all()
        logging.info(f"Репетативная задача отработала. Примеры: {examples=}")


@celery_instance.task(name="example_repeatable_task")
def template_example_repeatable_task():
    asyncio.run(get_all_examples_helper())
