from config import TARGET_INDUSTRIES
from typing import List, Tuple
import re

class LeadScorer:
    """Scoring engine for lead confidence"""
    
    def __init__(self):
        self.industries = TARGET_INDUSTRIES
        self.high_value_keywords = {
            "hiring": 0.15,
            "fundraising": 0.15,
            "funding": 0.15,
            "startup": 0.10,
            "launch": 0.10,
            "software company": 0.15,
            "saas": 0.12,
            "enterprise": 0.12,
            "api": 0.08,
            "ai": 0.10,
            "machine learning": 0.10,
            "data engineering": 0.10,
            "cloud": 0.08,
            "integration": 0.10,
            "implementation": 0.08,
            "looking for": 0.08,
            "need help": 0.08,
            "struggling": 0.07,
            "seeking": 0.07,
            "partnership": 0.12,
            "vendor": 0.08,
        }
        
        self.negative_keywords = {
            "hobby": -0.10,
            "student project": -0.10,
            "personal": -0.05,
            "just for fun": -0.10,
        }
    
    def score_lead(self, title: str, description: str, source: str) -> Tuple[float, str, str]:
        """
        Score a lead based on title and description
        Returns: (confidence_score, industry, matched_keywords_str)
        """
        text = f"{title} {description}".lower()
        score = 0.0
        matched_keywords = []
        industry = "Unknown"
        
        # Industry matching (base score)
        for ind in self.industries:
            if ind.lower() in text:
                score += 0.25
                industry = ind
                matched_keywords.append(ind)
                break
        
        # If no industry found, check for tech/business keywords
        if industry == "Unknown":
            if any(word in text for word in ["software", "tech", "app", "platform", "system"]):
                score += 0.15
                industry = "Technology"
                matched_keywords.append("technology")
        
        # High-value keyword matching
        for keyword, value in self.high_value_keywords.items():
            if keyword in text:
                score += value
                matched_keywords.append(keyword)
        
        # Negative keyword penalty
        for keyword, penalty in self.negative_keywords.items():
            if keyword in text:
                score += penalty
        
        # Source credibility boost
        source_boost = {
            "reddit_r_startups": 0.15,
            "hackernews": 0.20,
            "devpost": 0.15,
            "gdn": 0.10,
        }
        score += source_boost.get(source, 0.05)
        
        # Length bonus (more detailed = more serious)
        word_count = len(description.split())
        if word_count > 100:
            score += 0.10
        elif word_count > 50:
            score += 0.05
        
        # Limit score between 0 and 1
        score = min(max(score, 0.0), 1.0)
        
        # Remove duplicates
        matched_keywords = list(set(matched_keywords))
        
        return score, industry, ",".join(matched_keywords)
    
    def identify_trend_relevance(self, title: str, description: str) -> Tuple[str, float]:
        """Identify if content is about trends/events like hackathons/workshops"""
        text = f"{title} {description}".lower()
        
        trend_keywords = {
            "hackathon": ("hackathon", 0.9),
            "workshop": ("workshop", 0.9),
            "conference": ("conference", 0.8),
            "webinar": ("webinar", 0.8),
            "meetup": ("meetup", 0.7),
            "summit": ("summit", 0.7),
            "bootcamp": ("bootcamp", 0.8),
        }
        
        for trend_type, (keyword, confidence) in trend_keywords.items():
            if keyword in text:
                return trend_type, confidence
        
        return "news", 0.5
