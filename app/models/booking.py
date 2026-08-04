from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, ForeignKey, Integer, DateTime, Boolean
from app.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
import uuid

class Booking(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "bookings"
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), nullable=False)
    service_id: Mapped[str] = mapped_column(String(36), ForeignKey("services.id"), nullable=False)
    booking_time: Mapped[DateTime] = mapped_column(DateTime(timezone=True), nullable=False)
    note: Mapped[str | None] = mapped_column(String(255), nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="pending", nullable=False)  # pending, confirmed, canceled, completed
    is_paid: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    employee_id: Mapped[str | None] = mapped_column(String(36), ForeignKey("users.id"), nullable=True)  # Employee assigned to the booking