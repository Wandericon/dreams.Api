from sqlalchemy.orm import Session
from sqlalchemy import or_
from app import models, schemas

def get_dreams_with_filters(db: Session, author_id: Optional[int] = None, search: Optional[str] = None, skip: int = 0, limit: int = 10):
    query = db.query(models.Dream)
    if author_id is not None:
        query = query.filter(models.Dream.author_id == author_id)
    if search:
        # Простой полнотекстовый поиск в SQLite (без расширений)
        query = query.filter(models.Dream.description.ilike(f"%{search}%"))
    return query.offset(skip).limit(limit).all()

def get_dream_with_like_info(db: Session, dream_id: int, current_user_id: Optional[int] = None):
    dream = db.query(models.Dream).filter(models.Dream.id == dream_id).first()
    if not dream:
        return None
    likes_count = db.query(models.Like).filter(models.Like.dream_id == dream_id).count()
    is_liked = False
    if current_user_id:
        is_liked = db.query(models.Like).filter(
            models.Like.user_id == current_user_id,
            models.Like.dream_id == dream_id
        ).first() is not None
    return dream, likes_count, is_liked

def like_dream(db: Session, user_id: int, dream_id: int):
    # Проверка существования сна и что лайк ещё не поставлен
    like = db.query(models.Like).filter(
        models.Like.user_id == user_id,
        models.Like.dream_id == dream_id
    ).first()
    if like:
        return None   # уже лайкнут
    db_like = models.Like(user_id=user_id, dream_id=dream_id)
    db.add(db_like)
    db.commit()
    db.refresh(db_like)
    return db_like

def unlike_dream(db: Session, user_id: int, dream_id: int):
    like = db.query(models.Like).filter(
        models.Like.user_id == user_id,
        models.Like.dream_id == dream_id
    ).first()
    if not like:
        return False
    db.delete(like)
    db.commit()
    return True

def get_favorite_dreams(db: Session, user_id: int, skip: int = 0, limit: int = 10):
    return db.query(models.Dream).join(models.Like).filter(models.Like.user_id == user_id).offset(skip).limit(limit).all()