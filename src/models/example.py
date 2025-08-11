from sqlalchemy.orm import Mapped, mapped_column

from src.database import Base


class ExampleOrm(Base):
    __tablename__ = "example"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    surname: Mapped[str]
