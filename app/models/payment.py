from sqlalchemy import Boolean, ForeignKey, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
import uuid

class Payment(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "payments"
    booking_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("bookings.id"), nullable=False)
    amount: Mapped[float] = mapped_column(nullable=False)
    payment_method: Mapped[str] = mapped_column(String(20), nullable=False)  # e.g., credit_card, paypal
    status: Mapped[str] = mapped_column(String(20), default="pending", nullable=False)  # pending, completed, failed
    transaction_id: Mapped[str | None] = mapped_column(String(255), nullable=True)  # ID from payment gateway
    is_refunded: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    