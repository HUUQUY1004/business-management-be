from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import Date, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
import uuid

if TYPE_CHECKING:
    from app.models.user import User


class Employee(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "employees"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        unique=True,  # unique => quan he 1-1 voi users
        index=True,
        nullable=False,
    )
    employee_code: Mapped[str] = mapped_column(String(20), unique=True, index=True, nullable=False)
    position: Mapped[str | None] = mapped_column(String(100), nullable=True)
    department: Mapped[str | None] = mapped_column(String(100), nullable=True)
    hire_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    terminated_at: Mapped[date | None] = mapped_column(Date, nullable=True)
    base_salary: Mapped[Decimal | None] = mapped_column(Numeric(12, 2), nullable=True)
    commission_rate: Mapped[Decimal | None] = mapped_column(Numeric(5, 2), nullable=True) # commission percentage
    star: Mapped[Decimal | None] = mapped_column(Numeric(3, 2), nullable=True) # star rating for employee performance
    status: Mapped[str] = mapped_column(
        String(20), default="active", nullable=False
    )  # active, on_leave, terminated

    user: Mapped["User"] = relationship(back_populates="employee", lazy="selectin")

    def __repr__(self) -> str:
        return f"<Employee {self.employee_code}>"
