from fastapi import APIRouter, Body
from fastapi_cache.decorator import cache

from src.schemas.example import ExampleAddDTO, ExamplePatchDTO
from src.api.dependencies import DBDep
from src.services.examples import ExampleService
from src.exceptions import ObjectNotFoundException, ExampleNotFoundHTTPException

router = APIRouter(prefix="/examples", tags=["Пример"])


@router.get("/{example_id}")
@cache(expire=10)
async def get_example(db: DBDep, example_id: int):
    try:
        await ExampleService(db).get_example(example_id)
    except ObjectNotFoundException:
        raise ExampleNotFoundHTTPException


@router.delete("/{example_id}")
async def delete_example(db: DBDep, example_id: int):
    await ExampleService(db).delete_example(example_id)
    return {"status": "OK"}


@router.post("")
async def create_example(db: DBDep, data: ExampleAddDTO = Body()):
    example = await ExampleService(db).create_example(data)
    return {"status": "OK", "data": example}


@router.put("/{example_id}")
async def edit_hotel(db: DBDep, example_id: int, data: ExampleAddDTO):
    await ExampleService(db).edit_example_put(example_id, data)
    return {"status": "OK"}


@router.patch("/{example_id}")
async def edit_hotel_partially(db: DBDep, example_id: int, data: ExamplePatchDTO):
    await ExampleService(db).edit_example_patch(example_id, data, exclude_unset=True)
    return {"status": "OK"}
