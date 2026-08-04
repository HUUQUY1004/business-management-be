
#  import schema here to alembic can detect them and generate migrations
from app.db.base import Base
from app.models.booking import Booking
from app.models.booking_service import BookingService
from app.models.employee import Employee
from app.models.feedback import Feedback
from app.models.leave_request import LeaveRequest
from app.models.payment import Payment
from app.models.schedule import Schedule
from app.models.service import Service
from app.models.user import User

__all__ = [
    "Base",
    "Booking",
    "BookingService",
    "Employee",
    "LeaveRequest",
    "Payment",
    "Schedule",
    "Service",
    "User",
    "Feedback",
]
