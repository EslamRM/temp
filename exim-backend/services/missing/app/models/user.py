import uuid
import enum
from sqlalchemy import Column, String, Boolean, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from app.db.session import Base


class UserRole(str, enum.Enum):
    user = "user"
    volunteer = "volunteer"
    organization = "organization"
    official = "official"
    admin = "admin"


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=True)
    phone = Column(String(20), nullable=True, index=True)
    email = Column(String(100), nullable=True, index=True, unique=True)
    password_hash = Column(String, nullable=True)
    role = Column(
        SQLEnum(UserRole, name="userrole"), nullable=False, server_default="user"
    )
    is_verified = Column(Boolean, nullable=False, server_default="false")
