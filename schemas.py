from pydantic import BaseModel, Field
from typing import Annotated
from database import get_session, AsyncSession
from fastapi import Depends

class AddBookSchema(BaseModel):
    title: str
    author: str

class BookSchema(AddBookSchema):
    id: int

class PaginationParams(BaseModel):
    limit: int = Field(5, ga=0, le=100, description="Кол-во эл-тов")
    offset: int = Field(0, ge=0, description="Смещение для пагинации")


SessionDep = Annotated[AsyncSession, Depends(get_session)]
PaginationDep = Annotated[PaginationParams, Depends(PaginationParams)]
