from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import sys
import os

# Ensure the root directory is in the sys.path so we can import the scraper
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from google_maps_scraper import run_scraper

app = FastAPI()

class ScrapeRequest(BaseModel):
    url: str
    max_results: Optional[int] = 5
    extract_email: Optional[bool] = False

@app.get("/")
def home():
    return {"message": "Google Maps Scraper API is running. Use POST /api/scrape to start."}

@app.post("/api/scrape")
def scrape(request: ScrapeRequest):
    if not request.url:
        raise HTTPException(status_code=400, detail="URL is required")
    
    try:
        # Note: This is synchronous/blocking. 
        # For Vercel, this must finish within the function timeout (default 10s).
        results = run_scraper(
            url=request.url,
            max_results=request.max_results,
            extract_email=request.extract_email
        )
        return {"success": True, "data": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
