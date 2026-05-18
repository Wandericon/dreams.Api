from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_superuser = Column(Boolean, default=False)  # новый флаг
    created_at = Column(DateTime, default=datetime.utcnow)

    dreams = relationship("Dream", back_populates="author", cascade="all, delete-orphan")
    liked_dreams = relationship("Like", back_populates="user", cascade="all, delete-orphan")

class Dream(Base):
    __tablename__ = "dreams"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    author_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

    author = relationship("User", back_populates="dreams")
    likes = relationship("Like", back_populates="dream", cascade="all, delete-orphan")

class Like(Base):
    __tablename__ = "likes"
    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    dream_id = Column(Integer, ForeignKey("dreams.id"), primary_key=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="liked_dreams")
    dream = relationship("Dream", back_populates="likes")