from celery import Celery

from src.config import settings

celery_instance = Celery(
    "tasks",
    broker=settings.REDIS_URL,
    include=["src.tasks.tasks"],
)

celery_instance.conf.beat_schedule = {
    "example-any-name": {
        "task": "example_repeatable_task",
        "schedule": 30,
    }
}
