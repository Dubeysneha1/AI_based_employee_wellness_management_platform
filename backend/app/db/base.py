from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Import models below Base so they can register themselves without circular import errors
# from backend.app.models.user import User
# from backend.app.models.wellness_checkin import WellnessCheckin