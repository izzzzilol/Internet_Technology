
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models import Comment
from app.schemas import CommentCreate, CommentUpdate, CommentResponse


router = APIRouter(
    prefix="/comments",
    tags=["Comments"],
)


# Получение списка комментариев с фильтрацией по задаче
@router.get("/", response_model=list[CommentResponse])
def get_comments(
    task_id: int | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Comment)

    if task_id is not None:
        query = query.filter(Comment.task_id == task_id)

    return query.all()


# Получение комментария по ID
@router.get("/{comment_id}", response_model=CommentResponse)
def get_comment(comment_id: int, db: Session = Depends(get_db)):
    comment = db.query(Comment).filter(Comment.id == comment_id).first()

    if comment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Комментарий не найден",
        )

    return comment


# Создание комментария
@router.post(
    "/",
    response_model=CommentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_comment(
    comment_data: CommentCreate,
    db: Session = Depends(get_db),
):
    body = comment_data.body.strip()

    if not body:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Текст комментария не может быть пустым",
        )

    comment = Comment(
        task_id=comment_data.task_id,
        author_id=comment_data.author_id,
        body=body,
    )

    db.add(comment)

    try:
        db.commit()
        db.refresh(comment)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Не удалось создать комментарий. Проверьте существование задачи и автора.",
        )

    return comment


# Обновление комментария
@router.patch("/{comment_id}", response_model=CommentResponse)
def update_comment(
    comment_id: int,
    comment_data: CommentUpdate,
    db: Session = Depends(get_db),
):
    comment = db.query(Comment).filter(Comment.id == comment_id).first()

    if comment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Комментарий не найден",
        )

    update_data = comment_data.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Не переданы данные для обновления",
        )

    if update_data.get("body") is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Текст комментария не может быть пустым",
        )

    body = update_data["body"].strip()

    if not body:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Текст комментария не может быть пустым",
        )

    comment.body = body

    db.commit()
    db.refresh(comment)

    return comment


# Удаление комментария
@router.delete(
    "/{comment_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_comment(comment_id: int, db: Session = Depends(get_db)):
    comment = db.query(Comment).filter(Comment.id == comment_id).first()

    if comment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Комментарий не найден",
        )

    db.delete(comment)
    db.commit()
