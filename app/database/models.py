from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database.session import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, default="Eco Warrior")
    points = Column(Integer, default=0)
    co2_saved = Column(Float, default=0.0)

    items = relationship("Item", back_populates="owner")

class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    category = Column(String)
    condition = Column(String)
    action_taken = Column(String)  # REPAIR, DONATE, RESELL, UPCYCLE
    co2_offset = Column(Float)
    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="items")

class Organization(Base):
    __tablename__ = "organizations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    type = Column(String)  # NGO, Repair Shop, Recycling Center
    latitude = Column(Float)
    longitude = Column(Float)
    keywords = Column(String)  # Comma-separated: "clothes, electronics, plastic"