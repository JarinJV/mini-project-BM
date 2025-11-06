import os
from sqlalchemy import create_engine, Column, String, Integer, DateTime, Text, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

Base = declarative_base()

class ContentItem(Base):
    __tablename__ = "content_items"
    
    id = Column(String, primary_key=True)
    type = Column(String)
    timestamp = Column(DateTime)
    caption = Column(Text)
    caption_norm = Column(Text)
    transcript = Column(Text)
    sentiment_label = Column(String)
    sentiment_score = Column(Float)
    topic = Column(Integer)
    hashtags = Column(Text)
    
    def __repr__(self):
        return f"<ContentItem(id='{self.id}', type='{self.type}')>"

def get_engine():
    database_url = os.environ.get("DATABASE_URL")
    if not database_url:
        raise ValueError("DATABASE_URL environment variable not set")
    return create_engine(database_url)

def init_db():
    engine = get_engine()
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine)()

def get_session():
    engine = get_engine()
    return sessionmaker(bind=engine)()
