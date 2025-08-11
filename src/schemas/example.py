from pydantic import BaseModel


class ExampleAddDTO(BaseModel):
    name: str
    surname: str


class ExampleDTO(ExampleAddDTO):
    id: int


class ExamplePatchDTO(BaseModel):
    name: str | None = None
    surname: str | None = None
