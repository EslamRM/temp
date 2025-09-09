import uuid, enum
from sqlalchemy import Column, String, Boolean, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from app.db.session import Base

class OrgType(str, enum.Enum):
    police = "police"
    hospital = "hospital"
    ngo = "ngo"
    civil_defense = "civil_defense"

class Organization(Base):
    __tablename__ = "organizations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), nullable=False, index=True, unique=True)
    name = Column(String(150), nullable=False)
    type = Column(SQLEnum(OrgType, name="orgtype"), nullable=False)
    region = Column(String(100), nullable=True)
    verified = Column(Boolean, nullable=False, server_default="false")
