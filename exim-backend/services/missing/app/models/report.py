import uuid
import enum
from sqlalchemy import Column, String, Integer, Enum as SQLEnum, Text, TIMESTAMP
from sqlalchemy.dialects.postgresql import UUID
from geoalchemy2 import Geography
from app.db.session import Base

class Gender(str, enum.Enum):
    male = "male"
    female = "female"

class ReportStatus(str, enum.Enum):
    open = "open"
    under_review = "under_review"
    found = "found"
    closed = "closed"
    false_report = "false_report"

class HealthStatus(str, enum.Enum):
    healthy = "healthy"
    sick = "sick"
    disabled = "disabled"
    memory_loss = "memory_loss"

class Report(Base):
    __tablename__ = "reports"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    reporter_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    name = Column(String(100), nullable=True)
    age = Column(Integer, nullable=True)
    gender = Column(SQLEnum(Gender, name="gender"), nullable=True)
    description = Column(Text, nullable=True)
    last_seen_location = Column(Geography(geometry_type="POINT", srid=4326), nullable=True)
    last_seen_time = Column(TIMESTAMP(timezone=True), nullable=True)
    status = Column(SQLEnum(ReportStatus, name="reportstatus"), nullable=False, server_default="open")
    photo_url = Column(String, nullable=True)
    health_status = Column(SQLEnum(HealthStatus, name="healthstatus"), nullable=True)
