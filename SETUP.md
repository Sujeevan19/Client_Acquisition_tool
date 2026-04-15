# Client Acquisition Tool - Complete Setup Guide

## 🎯 Project Overview

This is a **fully functional prototype** that:
- ✅ Automatically fetches data from Reddit, Hacker News, Devpost, and includes mock enterprise data
- ✅ Scores each lead with confidence scores (0-1 scale)
- ✅ Identifies potential clients in: IT, Software, Salesforce, HRM, Finance, AI, Data Engineering
- ✅ Detects hackathons, workshops, and industry trends
- ✅ Provides a beautiful, real-time dashboard
- ✅ Includes filtering and archiving capabilities
- ✅ Has automatic background updates every 30 minutes

## 📁 Directory Structure

```
client-acquisition-tool/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── models.py              # Database models (Lead, Trend)
│   ├── database.py            # Database setup
│   ├── config.py              # Configuration
│   ├── lead_scorer.py         # Lead scoring engine
│   ├── data_fetchers.py       # API fetchers (Reddit, HN, Devpost)
│   ├── requirements.txt       # Python dependencies
│   └── .env.example           # Environment variables template
├── frontend/
│   ├── public/
│   │   └── index.html         # HTML template
│   ├── src/
│   │   ├── index.js           # React entry point
│   │   ├── index.css          # Global styles
│   │   ├── App.jsx            # Main App component
│   │   ├── App.css            # App styles
│   │   └── components/
│   │       ├── Dashboard.jsx  # Dashboard page
│   │       ├── Dashboard.css
│   │       ├── LeadsView.jsx  # Leads listing page
│   │       ├── LeadsView.css
│   │       ├── TrendsView.jsx # Trends/Events page
│   │       └── TrendsView.css
│   └── package.json           # Node dependencies
├── README.md                  # Full documentation
├── SETUP.md                   # This file
├── start.bat                  # Windows quick start
└── start.sh                   # macOS/Linux quick start
```

## 🚀 Installation Steps

### Option 1: Quick Start (Recommended)

**Windows:**
```bash
# Double-click the start.bat file
# OR run in PowerShell:
.\start.bat
```

**macOS/Linux:**
```bash
chmod +x start.sh
./start.sh
```

### Option 2: Manual Setup

#### Backend Setup

1. **Open terminal/PowerShell and navigate to project:**
```bash
cd client-acquisition-tool
cd backend
```

2. **Create virtual environment:**
```bash
# Windows
python -m venv venv
venv\Scripts\activate.bat

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

4. **(No .env file needed!)** The app uses Reddit's public JSON API - starts working immediately!

5. **Start backend server:**
```bash
python main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

✅ Backend is ready! Keep this terminal open.

#### Frontend Setup

1. **Open a NEW terminal/PowerShell and navigate to project:**
```bash
cd client-acquisition-tool
cd frontend
```

2. **Install Node dependencies:**
```bash
npm install
```

3. **Start frontend development server:**
```bash
npm start
```

The browser will automatically open and you'll see the dashboard!

## 🎨 What You'll See

### Dashboard Page
- Total leads identified
- High-quality leads count
- Average confidence score
- Charts showing leads by industry and source
- System information
- Refresh button for manual updates

### Leads Page
- Filter by industry, source, confidence score
- See all identified potential clients
- Confidence score (0-100%)
- Click "View Source" to see original posting
- Archive irrelevant leads

### Trends & Events Page
- Hackathons, workshops, conferences
- Relevant skill areas for team development
- Timeline (in X days, Today, etc.)
- Link to event details

## 🤖 Lead Scoring Explained

Each lead gets a confidence score based on:

**Scoring Factors:**
- **Industry Match** (+0.25): Contains IT, Software, Salesforce, etc.
- **Keywords** (+0.07-0.15): Hiring, Fundraising, Startup, Enterprise, etc.
- **Source Credibility** (+0.05-0.20): Hacker News gets highest boost
- **Content Length** (+0.05-0.10): More detailed = more serious
- **Negative Indicators** (-0.05-0.10): "hobby", "student", "personal"

**Example:**
```
"[Hiring] We're building AI-powered Salesforce integrations - 5 positions"
- Industry match (Salesforce): 0.25
- Keywords (hiring): 0.15
- Keywords (AI): 0.10
- Source credibility (Reddit): 0.05
- Total: 0.55 → 55% confidence ⭐
```

## 📊 Real Data vs. Demo Data

**Real Data Sources:**
- Reddit: Uses public API (no authentication needed)
- Hacker News: Firebase API (public, no auth)

**Demo Data Included:**
- Mock leads to demonstrate functionality
- Mock trends and hackathons
- Shows what platform will look like with real data

## 🔧 Configuration

To customize the tool, edit `backend/config.py`:

```python
# Add/remove industries to track
TARGET_INDUSTRIES = [
    "IT", "software", "salesforce", "hrm", 
    "finance", "ai", "data engineering"
]

# Change update frequency (in minutes)
UPDATE_INTERVAL_MINUTES = 30

# Change minimum score threshold
MIN_CONFIDENCE_SCORE = 0.5
```

## 📡 Adding Reddit API (No Longer Needed!)

**Good news:** The app now uses **Reddit's public JSON endpoints**, so NO credentials are required!

It fetches real Reddit data immediately from subreddits like:
- r/startups
- r/programming  
- r/webdev
- r/datascience
- And more!

## ⚙️ API Endpoints (for developers)

Backend runs at: **http://localhost:8000**

Key endpoints:
- `GET /api/leads` - Get all leads
- `GET /api/leads?industry=AI` - Filter by industry
- `GET /api/trends` - Get trends/events
- `GET /api/stats` - Get dashboard stats
- `GET /api/manual-fetch` - Trigger manual update
- `POST /api/leads/{id}/archive` - Archive a lead

Visit http://localhost:8000/docs for full API documentation (auto-generated Swagger UI)

## 🐛 Troubleshooting

### Problem: Backend won't start
**Solution:**
```bash
# Make sure Python 3.8+ is installed
python --version

# Try specifying Python explicitly
python3 main.py

# If port 8000 is in use, check what's using it:
# Windows: netstat -ano | findstr :8000
# Mac/Linux: lsof -i :8000
```

### Problem: Frontend shows blank page
**Solution:**
- Open browser DevTools (F12)
- Check Console tab for errors
- Make sure backend is running (try http://localhost:8000 in browser)
- Restart frontend: Ctrl+C in terminal, then `npm start`

### Problem: No leads appearing
**Solution:**
- Click "Refresh Now" button on dashboard
- Wait 5-10 seconds for data to load
- Check browser console for errors
- Make sure internet connection is working

### Problem: CORS error in browser console
**Solution:**
- This is normal for development
- Backend is configured to accept all origins
- In production, update `add_middleware` in `main.py`

## 🚀 Advanced: Production Deployment

### Deploy Backend (Example: Heroku)

1. Create `Procfile` in backend folder:
```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

2. Deploy:
```bash
cd backend
heroku create your-app-name
git push heroku main
```

### Deploy Frontend (Example: Vercel)

1. Create `.env.production` in frontend folder:
```
REACT_APP_API_URL=https://your-backend-url.com/api
```

2. Deploy:
```bash
cd frontend
npm install -g vercel
vercel
```

## 📞 Support & Next Steps

### Want to Enhance?
1. **Notifications**: Add Slack/email alerts for high-score leads
2. **Authentication**: Add team user accounts
3. **Database**: Migrate from SQLite to PostgreSQL
4. **More Sources**: Add LinkedIn, Twitter, Facebook Groups
5. **Advanced Scoring**: Use ML model for lead quality prediction

### Testing the API
Visit: http://localhost:8000/docs
- Try out all endpoints with the interactive Swagger UI
- See request/response examples

## 📝 Notes

- Database (SQLite) is automatically created on first run
- Leads are stored in `backend/leads.db`
- Delete this file to reset the database
- Background fetch runs every 30 minutes
- All data is safe and local to your computer

---

**You're all set! The platform is ready to identify leads in real-time! 🎯**

Need help? Check the troubleshooting section or review the main README.md
