from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# USERS

class UserCreate(BaseModel):
    email: EmailStr
    display_name: str = Field(min_length=1, max_length=255)
    role: Literal["operator", "admin"] = "operator"


class UserUpdate(BaseModel):
    email: EmailStr | None = None
    display_name: str | None = Field(default=None, min_length=1, max_length=255)
    role: Literal["operator", "admin"] | None = None


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    display_name: str
    role: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# PROJECTS

class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    description: str | None = None


class ProjectUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = None


class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# LABELS

class LabelCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    color: str = Field(default="#6b7280", pattern=r"^#[0-9A-Fa-f]{6}$")


class LabelUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    color: str | None = Field(default=None, pattern=r"^#[0-9A-Fa-f]{6}$")


class LabelResponse(BaseModel):
    id: int
    name: str
    color: str

    model_config = ConfigDict(from_attributes=True)


# TASKS

class TaskCreate(BaseModel):
    project_id: int
    assignee_id: int | None = None
    label_id: int | None = None
    title: str = Field(min_length=1, max_length=255)
    description: str | None = None
    status: Literal["open", "in_progress", "done"] = "open"
    priority: Literal["low", "medium", "high"] = "medium"


class TaskUpdate(BaseModel):
    project_id: int | None = None
    assignee_id: int | None = None
    label_id: int | None = None
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = None
    status: Literal["open", "in_progress", "done"] | None = None
    priority: Literal["low", "medium", "high"] | None = None


class TaskResponse(BaseModel):
    id: int
    project_id: int
    assignee_id: int | None
    label_id: int | None
    title: str
    description: str | None
    status: str
    priority: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# COMMENTS

class CommentCreate(BaseModel):
    task_id: int
    author_id: int
    body: str = Field(min_length=1)


class CommentUpdate(BaseModel):
    body: str | None = Field(default=None, min_length=1)


class CommentResponse(BaseModel):
    id: int
    task_id: int
    author_id: int
    body: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)