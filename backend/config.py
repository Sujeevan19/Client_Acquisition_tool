import os
from dotenv import load_dotenv

load_dotenv()

# Database
DATABASE_URL = "sqlite:///./leads.db"

# Reddit API (using public JSON endpoints - no credentials needed!)
REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT", "ClientAcquisitionTool/1.0")

# Target Industries
TARGET_INDUSTRIES = [
    "IT", "software", "salesforce", "hrm", 
    "finance", "ai", "data engineering", "ML",
    "cloud", "devops", "cybersecurity"
]

# Subreddits to monitor
SUBREDDITS = [
    "startups",
    "entreprenuers",
    "BusinessIntelligence",
    "datascience",
    "webdev",
    "programming",
    "softwareengineering",
    "cybersecurity",
    "business",
    "SalesforceAdmins",
    "sap"
]

# HackerNews keywords
HACKERNEWS_KEYWORDS = [
    "startup", "funding", "hiring", "launch", "company",
    "business", "saas", "product", "api", "hiring"
]

# DevPost keywords
DEVPOST_KEYWORDS = [
    "software", "enterprise", "ai", "startup", "data"
]

# Confidence score thresholds
MIN_CONFIDENCE_SCORE = 0.5
UPDATE_INTERVAL_MINUTES = 30  # Update every 30 minutes
