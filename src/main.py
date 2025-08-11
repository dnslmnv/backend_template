import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))  # noqa

import logging

logging.basicConfig(level=logging.INFO)

import uvicorn  # noqa
from fastapi import FastAPI  # noqa
from contextlib import asynccontextmanager  # noqa
from fastapi_cache import FastAPICache  # noqa
from fastapi_cache.backends.redis import RedisBackend  # noqa

from src.init import redis_manager  # noqa
from src.api.examples import router as example_router  # noqa


@asynccontextmanager
async def lifespan(app: FastAPI):
    await redis_manager.connect()
    FastAPICache.init(RedisBackend(redis_manager.redis), prefix="fastapi-cache")
    yield
    await redis_manager.close()


app = FastAPI(lifespan=lifespan)
app.include_router(example_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", reload=True)
