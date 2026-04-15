from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()

class Lead(Base):
    __tablename__ = "leads"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    source = Column(String, index=True)
    source_url = Column(String, unique=True, index=True)
    industry = Column(String, index=True)
    confidence_score = Column(Float, index=True)
    keywords_matched = Column(String)
    author = Column(String)
    created_at = Column(DateTime, index=True)
    discovered_at = Column(DateTime, default=datetime.utcnow, index=True)
    is_archived = Column(Boolean, default=False)
    lead_type = Column(String)
    
    def __repr__(self):
        return f"<Lead(title='{self.title}', confidence={self.confidence_score}, source='{self.source}')>"


class Trend(Base):
    __tablename__ = "trends"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    trend_type = Column(String)
    industry = Column(String, index=True)
    source = Column(String)
    source_url = Column(String)
    date = Column(DateTime, index=True)
    discovered_at = Column(DateTime, default=datetime.utcnow)
    skill_area = Column(String)
    
    def __repr__(self):
        return f"<Trend(title='{self.title}', type='{self.trend_type}')>"
