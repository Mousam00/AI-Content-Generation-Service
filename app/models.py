from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from app.database import base
from datetime import datetime

class ContentGeneration(base):
    __tablename__ = "content_generation"

    id = Column(Integer,primary_key=True,index=True)
    original_text=Column(String,nullable=False)
    platform= Column(String,index=True)
    tone= Column(String,index=True)
    generated_text= Column(String,nullable=False)
    input_hash = Column(String, unique=True,index=True)
    created_at= Column(DateTime,default=datetime.now)

