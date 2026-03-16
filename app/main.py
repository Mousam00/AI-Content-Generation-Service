from fastapi import FastAPI, HTTPException
from app.schemas import GenerateContentResponse,GenerateContentRequest
from app.database import sessionLocal
from app.crud import generate_hash,save_content,get_cached_content
from app.prompts import get_prompt
from app import models
from app.database import engine
from app.llm import generate_from_llm
from fastapi.middleware.cors import CORSMiddleware

models.base.metadata.create_all(engine)

app= FastAPI(title="AI Content Generation Service")
origins=["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    
)
@app.get("/")
async def health_check():
    return {"message": "Hello, World!"}

@app.post("/generate",response_model=GenerateContentResponse)
async def generate_responce(request: GenerateContentRequest):
    db=sessionLocal()
    input_hash=generate_hash(request.text,request.platform,request.tone)
    cached=get_cached_content(db,input_hash)
    if cached:
        return GenerateContentResponse(
            id=cached.id,
            original_text=cached.original_text,
            platform=cached.platform,
            tone=cached.tone,
            generated_text=cached.generated_text,
            from_cache=True
        )
    try:
        prompts = get_prompt(request.platform,request.tone,request.text)
    except ValueError as e:
        raise HTTPException(status_code=400,detail=str(e))
    generated_text=generate_from_llm(prompts)

    record=save_content(
        db,
        request.text,
        request.platform,
        request.tone,
        generated_text,
        input_hash
    )
    return GenerateContentResponse(
        id=1,
        original_text=request.text,
        platform=record.platform,
        tone=record.tone,
        generated_text=record.generated_text,
        from_cache=False
        )
@app.get("/history")
def get_history():
    db = sessionLocal()

    records = db.query(models.ContentGeneration)\
        .order_by(models.ContentGeneration.created_at.desc())\
        .limit(10)\
        .all()

    return records

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
    