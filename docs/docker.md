# Команды для проекта

## Alembic
Создание миграции
`alembic revision --autogenerate -m "Migration Name"`

Применение миграции
`alembic upgrade head`

### Rollback

Rollback на одну миграцию назад
`alembic downgrage -1`

Rollback к конкретной миграции
`alembic downgrade 8ac14e223d1e`


## Статический типизатор

В данном проекте используется pyright
`pyright`

## Линтер и форматер 

В данном проекте в качестве линтера и форматера используется ruff

### Линтер

Для просмотра предупреждений 
`ruff check`

Для просмотра предпреждений в конкретной директории
`ruff check src/`

### Форматер 

Для форматирования файлов
`ruff format`

Для форматирования файлов в конкретной директории
`ruff format src/`
