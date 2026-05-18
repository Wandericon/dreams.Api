from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List

# ... существующие схемы ...

class LikeResponse(BaseModel):
    user_id: int
    dream_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class DreamSearchParams(BaseModel):
    author_id: Optional[int] = None
    search: Optional[str] = None   # полнотекстовый поиск по description
    skip: int = 0
    limit: int = 10

class DreamWithLikes(DreamResponse):
    likes_count: int
    is_liked_by_current_user: bool   # только для авторизованных, иначе False