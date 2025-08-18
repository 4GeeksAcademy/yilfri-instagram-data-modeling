from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List

db = SQLAlchemy()


class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(
        String(24), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(
        String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)

    posts: Mapped[List["Post"]] = relationship(back_populates="user")
    comentarios: Mapped[List["Comentarios"]] = relationship(back_populates="user")

    likes: Mapped[List["Like"]] = relationship(back_populates="post")

    seguidores: Mapped[List["Seguidor"]] = relationship(back_populates="seguido")
    seguidos: Mapped[List["Seguidor"]] = relationship(back_populates="seguidor")

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            # do not serialize the password, its a security breach
        }


class Post(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    descripcion: Mapped[str] = mapped_column(String(1000), nullable=False)
    img: Mapped[str] = mapped_column(String(200), nullable=False)

    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    user: Mapped["User"] = relationship(back_populates="post")

    comentarios: Mapped[List["Comentario"]] = relationship(back_populates="post")

    likes: Mapped[List["Like"]] = relationship(back_populates="post")
    

    def serialize(self):
        return {
            "id": self.id,
            "username": self.username
        }


class Comentario(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    comentario: Mapped[str] = mapped_column(String(1000), nullable=False)

    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    user: Mapped["User"] = relationship(back_populates="comentario")

    post_id: Mapped[int] = mapped_column(ForeignKey("post.id"))
    post: Mapped["Post"] = relationship(back_populates="comentario")

    def serialize(self):
        return {
            "id": self.id,
            "descripcion": self.descripcion
        }

class Like(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    user: Mapped["User"] = relationship(back_populates="like")

    post_id: Mapped[int] = mapped_column(ForeignKey("post.id"))
    post: Mapped["Post"] = relationship(back_populates="like")

    def serialize(self):
        return {
            "id": self.id,
        }

class Seguidor(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)

    seguido_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    seguido: Mapped["User"] = relationship(foreign_keys=[seguido_id], back_populates="seguidores")

    seguidor_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    seguidor: Mapped["User"] = relationship(foreign_keys=[seguidor_id], back_populates="seguidos")

    def serialize(self):
        return {
            "id": self.id,
        }


    

