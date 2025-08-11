from fastapi import HTTPException


class TemplateException(Exception):
    detail = "Неожиданная ошибка"

    def __init__(self, *args, **kwargs):
        super().__init__(self.detail, *args, **kwargs)


class ObjectNotFoundException(TemplateException):
    detail = "Объект не найден"


class ObjectAlreadyExistsException(TemplateException):
    detail = "Похожий объект уже существует"


class TemplateHTTPException(HTTPException):
    status_code = 500
    detail = None

    def __init__(self):
        super().__init__(status_code=self.status_code, detail=self.detail)


class ExampleNotFoundHTTPException(TemplateHTTPException):
    status_code = 404
    detail = "Пример не найден"
