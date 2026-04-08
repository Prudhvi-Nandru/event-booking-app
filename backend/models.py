from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(String, default="user")

    # One user → many bookings
    bookings = relationship("Booking", back_populates="user", cascade="all, delete")


class Slot(Base):
    __tablename__ = "slots"

    id = Column(Integer, primary_key=True, index=True)

    category = Column(String, nullable=False)

    # Time info
    start = Column(String, nullable=False)   # e.g. "09:00"
    end = Column(String, nullable=False)     # e.g. "10:00"

    # Calendar mapping
    week = Column(Integer, default=1)
    day = Column(Integer, nullable=False)    # 0=Mon ... 6=Sun

    # One slot → one booking (max)
    booking = relationship(
        "Booking",
        back_populates="slot",
        uselist=False,
        cascade="all, delete"
    )


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    slot_id = Column(Integer, ForeignKey("slots.id"), nullable=False, unique=True)
    # unique=True → ensures only ONE user per slot ✅

    # Relationships
    user = relationship("User", back_populates="bookings")
    slot = relationship("Slot", back_populates="booking")