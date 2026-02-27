from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from model import generate_story  # your existing story generator

app = FastAPI(title="Urdu Story Generator")

# -------------------------
# Browser-friendly GET endpoint
# -------------------------
@app.get("/")
def root(
    prefix: str = Query("ایک دفعہ کا ذکر ہے", description="شروع کرنے کے لیے prefix"),
    max_sentences: int = Query(5, description="کُل جملوں کی تعداد")
):
    story = generate_story(prefix=prefix, max_sentences=max_sentences)
    # return as JSON, encoding ensures Urdu shows properly
    return JSONResponse(content={"story": story}, media_type="application/json; charset=utf-8")

# -------------------------
# POST endpoint for API
# -------------------------
from pydantic import BaseModel

class GenerateRequest(BaseModel):
    prefix: str = ""
    max_sentences: int = 5

class GenerateResponse(BaseModel):
    story: str

@app.post("/generate", response_model=GenerateResponse)
def generate(req: GenerateRequest):
    story = generate_story(prefix=req.prefix, max_sentences=req.max_sentences)
    return {"story": story}
