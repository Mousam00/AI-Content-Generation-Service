import hashlib
from sqlalchemy.orm import Session
from app.models import ContentGeneration

def generate_hash(text: str, platform: str, tone:str) -> str:
    raw=f"{text}|{platform}|{tone}"
    return hashlib.sha256(raw.encode()).hexdigest()

def get_cached_content(db:Session,input_hash:str):
    return db.query(ContentGeneration).filter(
        ContentGeneration.input_hash==input_hash
    ).first()
def save_content(
        db:Session,
        text:str,
        platform:str,
        tone:str,
        generated_text:str,
        input_hash:str
):
    record = ContentGeneration(
        original_text=text,
        platform=platform,
        tone=tone,
        generated_text=generated_text,
        input_hash=input_hash
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    return record