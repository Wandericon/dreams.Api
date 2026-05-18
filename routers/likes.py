from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, schemas, dependencies
from app.database import get_db

router = APIRouter(prefix="/likes", tags=["likes"])

@router.post("/{dream_id}", response_model=schemas.LikeResponse, status_code=201)
def like_dream(dream_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(dependencies.get_current_user)):
    # Проверяем существование сна
    dream = crud.get_dream(db, dream_id)
    if not dream:
        raise HTTPException(status_code=404, detail="Dream not found")
    like = crud.like_dream(db, current_user.id, dream_id)
    if not like:
        raise HTTPException(status_code=400, detail="Already liked")
    return like

@router.delete("/{dream_id}", status_code=204)
def unlike_dream(dream_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(dependencies.get_current_user)):
    success = crud.unlike_dream(db, current_user.id, dream_id)
    if not success:
        raise HTTPException(status_code=404, detail="Like not found")
    return

@router.get("/me/favorites", response_model=List[schemas.DreamResponse])
def get_my_favorites(skip: int = 0, limit: int = 10, db: Session = Depends(get_db), current_user: models.User = Depends(dependencies.get_current_user)):
    dreams = crud.get_favorite_dreams(db, current_user.id, skip, limit)
    return dreams