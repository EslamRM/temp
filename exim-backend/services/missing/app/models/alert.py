import uuid, enum
from sqlalchemy import Column, String, Text, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from app.db.session import Base

class AlertType(str, enum.Enum):
    push = "push"
    sms = "sms"
    email = "email"

class AlertStatus(str, enum.Enum):
    sent = "sent"
    delivered = "delivered"
    read = "read"

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    report_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    recipient_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    type = Column(SQLEnum(AlertType, name="alerttype"), nullable=False)
    message = Column(Text, nullable=False)
    status = Column(SQLEnum(AlertStatus, name="alertstatus"), nullable=False, server_default="sent")
