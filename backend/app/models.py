from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from .database import Base


class Industry(Base):
    __tablename__ = "industries"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    description = Column(Text)

    processes = relationship(
        "Process",
        back_populates="industry",
        cascade="all, delete-orphan"
    )


class Process(Base):
    __tablename__ = "processes"

    id = Column(Integer, primary_key=True, index=True)
    industry_id = Column(Integer, ForeignKey("industries.id"))
    name = Column(String(200), nullable=False)
    description = Column(Text)
    status = Column(String(50), default="active")

    industry = relationship("Industry", back_populates="processes")

    activities = relationship(
        "Activity",
        back_populates="process",
        cascade="all, delete-orphan"
    )


class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    process_id = Column(Integer, ForeignKey("processes.id"))
    name = Column(String(200), nullable=False)
    description = Column(Text)
    sequence_order = Column(Integer)
    role = Column(String(150))
    system = Column(String(150))

    process = relationship("Process", back_populates="activities")

    problems = relationship(
        "Problem",
        back_populates="activity",
        cascade="all, delete-orphan"
    )

    ai_opportunities = relationship(
        "AIOpportunity",
        back_populates="activity",
        cascade="all, delete-orphan"
    )

    future_activities = relationship(
        "FutureActivity",
        back_populates="activity",
        cascade="all, delete-orphan"
    )

    research_sources = relationship(
        "ResearchSource",
        back_populates="activity",
        cascade="all, delete-orphan"
    )


class Problem(Base):
    __tablename__ = "problems"

    id = Column(Integer, primary_key=True, index=True)
    activity_id = Column(Integer, ForeignKey("activities.id"))
    description = Column(Text, nullable=False)
    severity = Column(String(50))

    activity = relationship("Activity", back_populates="problems")


class AIOpportunity(Base):
    __tablename__ = "ai_opportunities"

    id = Column(Integer, primary_key=True, index=True)
    activity_id = Column(Integer, ForeignKey("activities.id"))
    name = Column(String(200), nullable=False)
    description = Column(Text)
    technology = Column(String(150))
    automation_level = Column(String(50))

    activity = relationship(
        "Activity",
        back_populates="ai_opportunities"
    )


class FutureActivity(Base):
    __tablename__ = "future_activities"

    id = Column(Integer, primary_key=True, index=True)
    activity_id = Column(Integer, ForeignKey("activities.id"))
    name = Column(String(200), nullable=False)
    description = Column(Text)
    ai_responsibility = Column(Text)
    human_responsibility = Column(Text)

    activity = relationship(
        "Activity",
        back_populates="future_activities"
    )


class ResearchSource(Base):
    __tablename__ = "research_sources"

    id = Column(Integer, primary_key=True, index=True)
    activity_id = Column(Integer, ForeignKey("activities.id"))
    title = Column(String(300), nullable=False)
    url = Column(String(500))
    source_type = Column(String(100))
    summary = Column(Text)

    activity = relationship(
        "Activity",
        back_populates="research_sources"
    )


class Benefit(Base):
    __tablename__ = "benefits"

    id = Column(Integer, primary_key=True, index=True)
    future_activity_id = Column(
        Integer,
        ForeignKey("future_activities.id")
    )
    name = Column(String(200), nullable=False)
    description = Column(Text)
    expected_impact = Column(Text)