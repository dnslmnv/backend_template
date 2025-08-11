from src.schemas.example import ExampleAddDTO, ExamplePatchDTO
from src.services.base import BaseService
from src.tasks.tasks import test_task


class ExampleService(BaseService):
    async def get_example(self, example_id: int):
        test_task.delay()  # type: ignore
        return await self.db.examples.get_one(id=example_id)

    async def delete_example(self, example_id: int):
        await self.db.examples.delete(id=example_id)
        await self.db.commit()

    async def create_example(self, data: ExampleAddDTO):
        example = await self.db.examples.add(data)
        await self.db.commit()
        return example

    async def edit_example_put(self, example_id: int, data: ExampleAddDTO):
        await self.db.examples.edit(data, id=example_id)
        await self.db.commit()

    async def edit_example_patch(
        self, example_id: int, data: ExamplePatchDTO, exclude_unset: bool = False
    ):
        await self.db.examples.edit(data, exclude_unset=exclude_unset, id=example_id)
        await self.db.commit()
