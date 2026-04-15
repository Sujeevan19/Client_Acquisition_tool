from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import desc, and_
from datetime import datetime, timedelta
from pydantic import BaseModel
from typing import List, Optional
import asyncio
import threading

from database import init_db, get_db, SessionLocal
from models import Lead, Trend
from lead_scorer import LeadScorer
from data_fetchers import get_all_fetchers_data, RedditFetcher, HackerNewsFetcher, GeneralDataFetcher
from config import MIN_CONFIDENCE_SCORE, UPDATE_INTERVAL_MINUTES

# Initialize database
init_db()

app = FastAPI(title="Client Acquisition Tool")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for API responses
class LeadResponse(BaseModel):
    id: int
    title: str
    description: str
    source: str
    source_url: str
    industry: str
    confidence_score: float
    keywords_matched: str
    author: str
    created_at: datetime
    discovered_at: datetime
    lead_type: str
    
    class Config:
        from_attributes = True

class TrendResponse(BaseModel):
    id: int
    title: str
    description: str
    trend_type: str
    industry: str
    source: str
    source_url: str
    date: datetime
    skill_area: str
    
    class Config:
        from_attributes = True

class StatsResponse(BaseModel):
    total_leads: int
    high_confidence_leads: int
    leads_by_industry: dict
    leads_by_source: dict
    trends_count: int
    avg_confidence_score: float

# Background task to fetch and score leads
def fetch_and_score_leads():
    """Background task to continuously fetch and score leads"""
    scorer = LeadScorer()
    
    while True:
        try:
            print(f"[{datetime.now()}] Starting lead fetch and score...")
            
            all_leads, all_trends = get_all_fetchers_data()
            db = SessionLocal()
            
            # Process leads
            for lead_data in all_leads:
                # Check if lead already exists
                existing = db.query(Lead).filter(
                    Lead.source_url == lead_data.get("source_url")
                ).first()
                
                if not existing:
                    # Score the lead
                    confidence, industry, keywords = scorer.score_lead(
                        lead_data.get("title", ""),
                        lead_data.get("description", ""),
                        lead_data.get("source", "")
                    )
                    
                    # Identify trend type
                    lead_type = lead_data.get("trend_type", "client")
                    
                    # Only save if confidence is above threshold
                    if confidence >= MIN_CONFIDENCE_SCORE:
                        new_lead = Lead(
                            title=lead_data.get("title", "")[:500],
                            description=lead_data.get("description", "")[:2000],
                            source=lead_data.get("source", ""),
                            source_url=lead_data.get("source_url", ""),
                            industry=industry,
                            confidence_score=confidence,
                            keywords_matched=keywords,
                            author=lead_data.get("author", "Unknown"),
                            created_at=lead_data.get("created_at", datetime.now()),
                            lead_type=lead_type,
                        )
                        db.add(new_lead)
                        print(f"   Added lead: {lead_data.get('title', '')[:50]}... (score: {confidence:.2f})")
            
            # Process trends
            for trend_data in all_trends:
                existing_trend = db.query(Trend).filter(
                    and_(
                        Trend.title == trend_data.get("title"),
                        Trend.source == trend_data.get("source")
                    )
                ).first()
                
                if not existing_trend:
                    new_trend = Trend(
                        title=trend_data.get("title", "")[:500],
                        description=trend_data.get("description", "")[:2000],
                        trend_type=trend_data.get("trend_type", "news"),
                        industry=trend_data.get("industry", ""),
                        source=trend_data.get("source", ""),
                        source_url=trend_data.get("source_url", ""),
                        date=trend_data.get("date", datetime.now()),
                        skill_area=trend_data.get("skill_area", ""),
                    )
                    db.add(new_trend)
                    print(f"   Added trend: {trend_data.get('title', '')[:50]}...")
            
            db.commit()
            db.close()
            
            print(f"[{datetime.now()}] Lead fetch and score completed. Waiting {UPDATE_INTERVAL_MINUTES} minutes...")
            
        except Exception as e:
            print(f"Error in fetch_and_score_leads: {e}")
        
        # Sleep for configured interval
        asyncio.run(asyncio.sleep(UPDATE_INTERVAL_MINUTES * 60))

# Start background task
@app.on_event("startup")
async def startup_event():
    """Start background task on app startup"""
    # Run initial fetch
    thread = threading.Thread(target=fetch_and_score_leads, daemon=True)
    thread.start()

# API Endpoints

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "Client Acquisition Tool",
        "version": "1.0.0",
        "description": "Real-time lead and opportunity identification from multiple sources"
    }

@app.get("/api/leads", response_model=List[LeadResponse])
async def get_leads(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    industry: Optional[str] = None,
    source: Optional[str] = None,
    min_score: float = Query(0.5, ge=0, le=1),
    db: Session = Depends(get_db)
):
    """Get all leads with optional filtering"""
    query = db.query(Lead).filter(
        and_(
            Lead.confidence_score >= min_score,
            Lead.is_archived == False
        )
    )
    
    if industry:
        query = query.filter(Lead.industry.ilike(f"%{industry}%"))
    
    if source:
        query = query.filter(Lead.source == source)
    
    leads = query.order_by(desc(Lead.confidence_score)).offset(skip).limit(limit).all()
    return leads

@app.get("/api/leads/{lead_id}", response_model=LeadResponse)
async def get_lead(lead_id: int, db: Session = Depends(get_db)):
    """Get a specific lead by ID"""
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    return lead

@app.get("/api/trends", response_model=List[TrendResponse])
async def get_trends(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    trend_type: Optional[str] = None,
    industry: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get all trends and opportunities"""
    query = db.query(Trend)
    
    if trend_type:
        query = query.filter(Trend.trend_type == trend_type)
    
    if industry:
        query = query.filter(Trend.industry.ilike(f"%{industry}%"))
    
    trends = query.order_by(desc(Trend.date)).offset(skip).limit(limit).all()
    return trends

@app.get("/api/stats", response_model=StatsResponse)
async def get_stats(db: Session = Depends(get_db)):
    """Get dashboard statistics"""
    total_leads = db.query(Lead).filter(Lead.is_archived == False).count()
    high_confidence = db.query(Lead).filter(
        and_(Lead.confidence_score >= 0.7, Lead.is_archived == False)
    ).count()
    
    # Get leads by industry
    industries = db.query(Lead.industry, Lead.industry).distinct().all()
    leads_by_industry = {}
    for ind, _ in industries:
        count = db.query(Lead).filter(
            and_(Lead.industry == ind, Lead.is_archived == False)
        ).count()
        if count > 0:
            leads_by_industry[ind] = count
    
    # Get leads by source
    sources = db.query(Lead.source).distinct().all()
    leads_by_source = {}
    for (source,) in sources:
        count = db.query(Lead).filter(
            and_(Lead.source == source, Lead.is_archived == False)
        ).count()
        if count > 0:
            leads_by_source[source] = count
    
    # Calculate average confidence score
    avg_score = db.query(Lead).filter(Lead.is_archived == False).all()
    avg_confidence = sum(l.confidence_score for l in avg_score) / len(avg_score) if avg_score else 0
    
    trends_count = db.query(Trend).count()
    
    return StatsResponse(
        total_leads=total_leads,
        high_confidence_leads=high_confidence,
        leads_by_industry=leads_by_industry,
        leads_by_source=leads_by_source,
        trends_count=trends_count,
        avg_confidence_score=avg_confidence
    )

@app.post("/api/leads/{lead_id}/archive")
async def archive_lead(lead_id: int, db: Session = Depends(get_db)):
    """Archive a lead (mark as not relevant)"""
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    
    lead.is_archived = True
    db.commit()
    return {"message": "Lead archived successfully"}

@app.get("/api/manual-fetch")
async def manual_fetch(db: Session = Depends(get_db)):
    """Manually trigger a fetch (useful for testing)"""
    scorer = LeadScorer()
    
    try:
        all_leads, all_trends = get_all_fetchers_data()
        
        added_leads = 0
        added_trends = 0
        
        # Process leads
        for lead_data in all_leads:
            existing = db.query(Lead).filter(
                Lead.source_url == lead_data.get("source_url")
            ).first()
            
            if not existing:
                confidence, industry, keywords = scorer.score_lead(
                    lead_data.get("title", ""),
                    lead_data.get("description", ""),
                    lead_data.get("source", "")
                )
                
                if confidence >= MIN_CONFIDENCE_SCORE:
                    new_lead = Lead(
                        title=lead_data.get("title", "")[:500],
                        description=lead_data.get("description", "")[:2000],
                        source=lead_data.get("source", ""),
                        source_url=lead_data.get("source_url", ""),
                        industry=industry,
                        confidence_score=confidence,
                        keywords_matched=keywords,
                        author=lead_data.get("author", "Unknown"),
                        created_at=lead_data.get("created_at", datetime.now()),
                        lead_type="client",
                    )
                    db.add(new_lead)
                    added_leads += 1
        
        # Process trends
        for trend_data in all_trends:
            new_trend = Trend(
                title=trend_data.get("title", "")[:500],
                description=trend_data.get("description", "")[:2000],
                trend_type=trend_data.get("trend_type", "news"),
                industry=trend_data.get("industry", ""),
                source=trend_data.get("source", ""),
                source_url=trend_data.get("source_url", ""),
                date=trend_data.get("date", datetime.now()),
                skill_area=trend_data.get("skill_area", ""),
            )
            db.add(new_trend)
            added_trends += 1
        
        db.commit()
        
        return {
            "message": "Fetch completed",
            "leads_added": added_leads,
            "trends_added": added_trends,
            "timestamp": datetime.now()
        }
    
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
