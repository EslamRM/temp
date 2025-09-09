import uuid, enum
from sqlalchemy import Column, String, Boolean, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from app.db.session import Base

class Specialty(str, enum.Enum):
    field_search = "field_search"
    psychological_support = "psychological_support"
    first_aid = "first_aid"
    media_support = "media_support"

class Volunteer(Base):
    __tablename__ = "volunteers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), nullable=False, index=True, unique=True)
    specialty = Column(SQLEnum(Specialty, name="specialty"), nullable=True)
    region = Column(String(100), nullable=True)
    documents_url = Column(String, nullable=True)
    verified = Column(Boolean, nullable=False, server_default="false")
