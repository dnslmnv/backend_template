from src.repositories.mappers.base import DataMapper
from src.models.example import ExampleOrm
from src.schemas.example import ExampleDTO


class ExampleDataMapper(DataMapper):
    db_model = ExampleOrm
    schema = ExampleDTO
