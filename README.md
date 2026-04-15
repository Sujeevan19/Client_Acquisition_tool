# Client Acquisition Tool - Setup & Run Guide

A real-time lead and opportunity identification system that monitors Reddit, Hacker News, Devpost, and other sources to identify potential clients related to your target industries.

## 🎯 Features

- **Real-time Lead Identification**: Monitors multiple sources (Reddit, Hacker News, Devpost) for potential leads
- **Confidence Scoring**: AI-powered scoring system (0-1 scale) to rank lead quality
- **Industry Filtering**: Targets specific industries (IT, Software, Salesforce, HRM, Finance, AI, Data Engineering)
- **Trend & Event Detection**: Identifies hackathons, workshops, conferences, and industry trends
- **Beautiful Dashboard**: Modern React-based dashboard with real-time updates
- **Automatic Monitoring**: Background tasks continuously fetch and score new leads

## 📋 Prerequisites

- Python 3.8+
- Node.js 14+ with npm
- Git

## 🚀 Quick Start

### Step 1: Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a Python virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create `.env` file (optional, only User-Agent):
```bash
# .env file (completely optional!)
REDDIT_USER_AGENT=ClientAcquisitionTool/1.0
```

Note: The app uses **Reddit's public JSON API** - no credentials needed! 
It fetches real Reddit data instantly + Hacker News data + mock enterprise leads.

6. Start the backend server:
```bash
python main.py
```

The API will be available at: **http://localhost:8000**

### Step 2: Frontend Setup

1. In a new terminal, navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The dashboard will open at: **http://localhost:3000**

## 📊 Dashboard Overview

### Pages:

1. **Dashboard**: Real-time statistics and charts
   - Total leads identified
   - High-quality leads (confidence ≥ 0.7)
   - Average confidence score
   - Leads by industry and source
   - Trends and events

2. **Leads**: Detailed view of all identified leads
   - Filter by industry, source, and confidence score
   - View confidence score for each lead
   - Link to original source
   - Archive irrelevant leads

3. **Trends & Events**: Upcoming opportunities for team skill development
   - Hackathons, workshops, conferences
   - Relevant skill areas
   - Timeline view

## 🔍 How the Scoring Works

The lead scoring system analyzes titles and descriptions to identify:
- **Industry match** (+0.25): IT, Software, Salesforce, HRM, Finance, AI, Data Engineering
- **Keywords** (+0.07-0.15 each): Hiring, Fundraising, Startup, Enterprise, API, etc.
- **Source credibility** (+0.05-0.20): Hacker News gets higher boost than Reddit
- **Content depth** (+0.05-0.10): Longer, more detailed posts score higher
- **Negative signals** (-0.05-0.10): "hobby", "personal", "student project"

**Final score range**: 0.0 to 1.0
**Display threshold**: ≥ 0.50

## 📡 Data Sources

- **Reddit**: r/startups, r/programming, r/webdev, r/datascience, etc. (public JSON API - no auth needed!)
- **Hacker News**: Top stories filtered by keywords
- **Devpost**: Hackathons and projects
- **Mock Data**: Demo leads for testing (included)

## 📅 Update Schedule

- **Automatic**: Every 30 minutes (background task)
- **Manual**: Use "Refresh Now" button on dashboard
- **On Startup**: Initial fetch when backend starts

## 📌 API Endpoints

### Leads
- `GET /api/leads` - Get all leads (with filters)
- `GET /api/leads/{id}` - Get specific lead
- `POST /api/leads/{id}/archive` - Archive a lead

### Trends
- `GET /api/trends` - Get all trends (with filters)

### Stats
- `GET /api/stats` - Get dashboard statistics

### Manual Operations
- `GET /api/manual-fetch` - Trigger manual data fetch

## 🔧 Configuration

Edit `backend/config.py` to customize:

```python
# Target industries
TARGET_INDUSTRIES = [
    "IT", "software", "salesforce", "hrm", 
    "finance", "ai", "data engineering", "ML"
]

# Update frequency
UPDATE_INTERVAL_MINUTES = 30

# Minimum score to display
MIN_CONFIDENCE_SCORE = 0.5
```

## 🐛 Troubleshooting

### Backend won't start
- Check if port 8000 is available
- Ensure Python virtual environment is activated
- Run `pip install -r requirements.txt` again

### Frontend shows blank page
- Check if backend is running (http://localhost:8000)
- Clear browser cache
- Run `npm start` again in frontend directory

### No leads showing
- Click "Refresh Now" button to manually trigger fetch
- Check browser console for errors (F12)
- Ensure backend is running

### CORS error
- Backend CORS is set to allow all origins (*, recommended for development)
- In production, update in `main.py` `add_middleware` configuration

## 🚀 Next Steps

1. **Production Deployment**:
   - Deploy backend to AWS/Heroku/DigitalOcean
   - Deploy frontend to Vercel/Netlify
   - Use environment variables for sensitive data

2. **API Credentials**:
   - Get Reddit API credentials from https://www.reddit.com/prefs/apps
   - Set in `.env` file for real Reddit data

3. **Database**:
   - Currently uses SQLite (file-based)
   - For production, migrate to PostgreSQL or MySQL

4. **Notifications**:
   - Add email/Slack notifications for high-quality leads
   - Set up webhooks for real-time alerts

5. **Team Integration**:
   - Share dashboard with your team
   - Add user authentication
   - Add team notes/comments on leads

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review API logs in browser console
3. Check backend terminal output

## 📄 License

MIT License - Feel free to modify and use for your organization.

---

**Happy Lead Hunting! 🎯**
