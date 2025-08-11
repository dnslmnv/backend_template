from src.repositories.base import BaseRepository
from src.models.example import ExampleOrm
from src.repositories.mappers.mappers import ExampleDataMapper


class ExampleRepository(BaseRepository):
    model = ExampleOrm
    mapper = ExampleDataMapper
