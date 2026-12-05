from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models import Label
from app.schemas import LabelCreate, LabelUpdate, LabelResponse


router = APIRouter(
    prefix="/labels",
    tags=["Labels"],
)
@router.get("/", response_model=list[LabelResponse])
def get_labels(db: Session = Depends(get_db)):
    labels = db.query(Label).all()
    return labels
@router.get("/{label_id}", response_model=LabelResponse)
def get_label(label_id: int, db: Session = Depends(get_db)):
    label = db.query(Label).filter(Label.id == label_id).first()

    if label is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Метка не найдена",
        )

    return label
@router.post(
    "/",
    response_model=LabelResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_label(label_data: LabelCreate, db: Session = Depends(get_db)):
    label = Label(
        name=label_data.name,
        color=label_data.color,
    )

    db.add(label)

    try:
        db.commit()
        db.refresh(label)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Метка с таким названием уже существует.",
        )

    return label
@router.patch("/{label_id}", response_model=LabelResponse)
def update_label(
    label_id: int,
    label_data: LabelUpdate,
    db: Session = Depends(get_db),
):
    label = db.query(Label).filter(Label.id == label_id).first()

    if label is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Метка не найдена",
        )

    update_data = label_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        if value is None:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"Поле {field} не может быть пустым",
            )

        setattr(label, field, value)

    try:
        db.commit()
        db.refresh(label)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Метка с таким названием уже существует.",
        )

    return label
@router.delete("/{label_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_label(label_id: int, db: Session = Depends(get_db)):
    label = db.query(Label).filter(Label.id == label_id).first()

    if label is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Метка не найдена",
        )

    db.delete(label)
    db.commit()
