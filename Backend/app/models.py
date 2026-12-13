from sqlalchemy import Column, Integer, String, Text, DateTime, func
from .database import Base


class ListingMaster(Base):
    __tablename__ = "listing_master"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    business_name = Column(String(255), nullable=False)
    category = Column(String(100), nullable=False, index=True)
    city = Column(String(100), nullable=False, index=True)
    address = Column(Text, nullable=True)
    phone = Column(String(50), nullable=True)
    source = Column(String(50), nullable=False, default="Justdial", index=True)
    created_at = Column(DateTime, server_default=func.getdate())