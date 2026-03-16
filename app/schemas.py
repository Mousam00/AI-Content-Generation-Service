from pydantic import BaseModel, Field
from typing import Optional,Dict


class GenerateContentRequest(BaseModel):
    text: str = Field(...,min_length=10, max_length=500, description="original post content")
    platform: str = Field(...,description="Target platform: linkedin, twitter, instagram")
    tone: str = Field(...,description="Tone: formal, casual, professional")
    

class GenerateContentResponse(BaseModel):
    id : int
    original_text : str
    platform : str
    tone : str
    generated_text : str
    from_cache : bool

class StatsResponse(BaseModel):
    total_requests: int
    cache_hits: int