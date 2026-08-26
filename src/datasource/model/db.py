from uuid import UUID
from sqlalchemy import JSON,String,ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class GameModel(Base):
    __tablename__ = "games"

    id: Mapped[UUID] = mapped_column(primary_key=True)
    state: Mapped[str] = mapped_column(String(10), nullable=False)
    board: Mapped[list[list[int]]] = mapped_column(JSON)
    type: Mapped[str] = mapped_column(String(10), nullable=False)
    player1_id: Mapped[UUID] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"),nullable=False)
    player2_id: Mapped[UUID | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"),nullable=True)
    player_curr_id: Mapped[UUID | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"),nullable=True)


class UserModelDB(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(primary_key=True)
    login: Mapped[str] = mapped_column(String(20), nullable=False,unique=True)
    password: Mapped[str] = mapped_column(String(60), nullable=False)