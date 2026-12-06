
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


# Допустимые статусы задачи
TaskStatus = Literal["open", "in_progress", "done"]

# Допустимые приоритеты задачи
TaskPriority = Literal["low", "medium", "high"]


# Схема создания проекта
class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = None


# Схема обновления проекта
class ProjectUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = None


# Схема ответа с информацией о проекте
class ProjectRead(BaseModel):
    id: int
    name: str
    description: str | None

    model_config = ConfigDict(from_attributes=True)


# Схема создания задачи
class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    status: TaskStatus = "open"
    priority: TaskPriority = "medium"
    project_id: int = Field(gt=0)


# Схема обновления задачи
class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    status: TaskStatus | None = None
    priority: TaskPriority | None = None
    project_id: int | None = Field(default=None, gt=0)


# Схема ответа с информацией о задаче
class TaskRead(BaseModel):
    id: int
    title: str
    description: str | None
    status: TaskStatus
    priority: TaskPriority
    project_id: int

    model_config = ConfigDict(from_attributes=True)
