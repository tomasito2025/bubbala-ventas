from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional, Dict, Any
import uvicorn
import os
from .agents import WolfSwarm
from .memory import SalesMemory
from .assets_engine import generate_dynamic_landing_page
from .scraper import scrape_url, smart_search

app = FastAPI(title="Bubbala Neuro-Sales Brain")

# Mount static files for landing pages
os.makedirs("backend/static", exist_ok=True)
app.mount("/static", StaticFiles(directory="backend/static"), name="static")

# Initialize Core Systems
swarm = WolfSwarm()
memory = SalesMemory()

# --- Data Models ---
class LeadInput(BaseModel):
    name: str
    rubro: str
    history: Optional[str] = ""
    platform: Optional[str] = "WhatsApp"
    url: Optional[str] = None
    phone: Optional[str] = None
    business_size: Optional[str] = "PyME" # Micro, PyME, Grande
    active_platforms: Optional[str] = "Instagram" # Instagram, LinkedIn, TikTok
    current_metrics: Optional[str] = "Desconocido" # Seguidores, Ventas, etc.

class OfferInput(BaseModel):
    lead_name: str
    product: str
    agent_copy: str

# --- Endpoints ---

@app.get("/")
def health_check():
    return {"status": "active", "system": "Bubbala Neuro-Core v1.0"}

@app.post("/analyze_lead")
def analyze_lead(lead: LeadInput):
    """Phase 1: Sherlock profiles the lead."""
    
    scraped_data = ""
    search_data = ""
    
    # 1. Direct URL Scraping
    if lead.url:
        scraped_data = scrape_url(lead.url)
        
    # 2. Smart Investigation (Sherlock)
    # Always run search if we have name or phone
    if lead.phone or lead.name:
        search_data = smart_search(lead.name, lead.rubro, lead.phone)

    # Enrich lead data
    full_data = lead.dict()
    if scraped_data: full_data['scraped_info'] = scraped_data
    if search_data: full_data['search_info'] = search_data
        
    profile = swarm.profiler_agent(full_data)
    return {
        "profile": profile, 
        "scraped_data": scraped_data,
        "search_data": search_data
    }

@app.post("/generate_strategy")
def generate_strategy(lead: LeadInput, profile: Dict[str, Any]):
    """Phase 2: Kasparov plans the move."""
    strategy = swarm.strategist_agent(profile, lead.history)
    return {"strategy": strategy}

class ContentInput(BaseModel):
    lead: LeadInput
    strategy: Dict[str, Any]
    product: str

@app.post("/create_content")
def create_content(data: ContentInput):
    """Phase 3: Da Vinci creates the asset."""
    content = swarm.creator_agent(data.strategy, data.lead.name, data.product)
    return {"content": content}

@app.post("/generate_landing_page")
def generate_landing(offer: OfferInput):
    """Phase 4: Value Hallucination."""
    html = generate_dynamic_landing_page(offer.lead_name, {"product": offer.product}, offer.agent_copy)
    
    # Save to file
    filename = f"propuesta_{offer.lead_name.replace(' ', '_').lower()}.html"
    filepath = os.path.join("backend/static", filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html)
        
    return {
        "html": html, 
        "url": f"http://localhost:8000/static/{filename}"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
