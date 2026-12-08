from app.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String



class User(Base):
    __tablename__ = "users"
    __table_args__ = {"comment": "User Table"}

    username: Mapped[str] = mapped_column(String(50), comment="Username", nullable=False)
    password: Mapped[str] = mapped_column(String(50), comment="Password", nullable=False)
    name: Mapped[str] = mapped_column(String(50), comment="Name", nullable=False)
    role: Mapped[str] = mapped_column(String(50), comment="Role: student - Student, admin - Administrator", nullable=False)
    email: Mapped[str | None] = mapped_column(String(50), comment="Email")
    phone: Mapped[str | None] = mapped_column(String(50), comment="Phone")
    avatar: Mapped[str | None] = mapped_column(String(50), comment="Avatar")
    status: Mapped[int] = mapped_column(default=1, comment="Status: 0 - Disabled, 1 - Active")
