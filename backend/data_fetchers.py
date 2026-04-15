import requests
import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from config import REDDIT_USER_AGENT
from config import SUBREDDITS, HACKERNEWS_KEYWORDS, DEVPOST_KEYWORDS

class RedditFetcher:
    """Fetch data from Reddit using public JSON endpoints (no credentials needed!)"""
    
    def __init__(self):
        self.base_url = "https://www.reddit.com"
        # Reddit's public API accepts requests with a User-Agent
        self.headers = {
            "User-Agent": REDDIT_USER_AGENT,
            "Accept": "application/json"
        }
    
    def fetch_subreddit_posts(self, subreddit: str, limit: int = 25) -> List[Dict]:
        """Fetch recent posts from a subreddit using public JSON endpoint"""
        posts = []
        try:
            # Reddit exposes public JSON by adding .json to any URL
            url = f"{self.base_url}/r/{subreddit}/new.json"
            params = {
                "limit": limit,
                "t": "week"  # Get posts from the week (more data)
            }
            
            response = requests.get(
                url, 
                headers=self.headers, 
                params=params, 
                timeout=10
            )
            response.raise_for_status()
            
            data = response.json()
            
            # Extract posts from Reddit's JSON structure
            for post in data.get("data", {}).get("children", []):
                post_data = post.get("data", {})
                
                # Skip deleted/removed posts
                if post_data.get("author") == "[deleted]":
                    continue
                
                posts.append({
                    "title": post_data.get("title", ""),
                    "description": post_data.get("selftext", ""),
                    "source": f"reddit_r_{subreddit}",
                    "source_url": f"https://reddit.com{post_data.get('permalink', '')}",
                    "author": post_data.get("author", "Unknown"),
                    "created_at": datetime.fromtimestamp(post_data.get("created_utc", 0)),
                    "upvotes": post_data.get("ups", 0),
                })
        except requests.exceptions.RequestException as e:
            print(f"Error fetching subreddit r/{subreddit}: {e}")
        except Exception as e:
            print(f"Unexpected error fetching subreddit r/{subreddit}: {e}")
        
        return posts
    
    def fetch_all_subreddits(self) -> List[Dict]:
        """Fetch posts from all configured subreddits"""
        all_posts = []
        for subreddit in SUBREDDITS:
            try:
                posts = self.fetch_subreddit_posts(subreddit)
                all_posts.extend(posts)
                print(f"✓ Fetched {len(posts)} posts from r/{subreddit}")
            except Exception as e:
                print(f"✗ Failed to fetch r/{subreddit}: {e}")
                continue
        
        return all_posts


class HackerNewsFetcher:
    """Fetch data from Hacker News"""
    
    def __init__(self):
        self.base_url = "https://hacker-news.firebaseio.com/v0"
    
    def fetch_top_stories(self, limit: int = 30) -> List[Dict]:
        """Fetch top stories from Hacker News"""
        stories = []
        try:
            # Get top story IDs
            response = requests.get(f"{self.base_url}/topstories.json", timeout=10)
            response.raise_for_status()
            story_ids = response.json()[:limit]
            
            for story_id in story_ids:
                try:
                    # Get story details
                    story_response = requests.get(f"{self.base_url}/item/{story_id}.json", timeout=5)
                    story_response.raise_for_status()
                    story = story_response.json()
                    
                    # Check if any keywords match
                    title = story.get("title", "").lower()
                    url = story.get("url", "")
                    
                    if any(keyword in title for keyword in HACKERNEWS_KEYWORDS):
                        stories.append({
                            "title": story.get("title", ""),
                            "description": story.get("text", ""),
                            "source": "hackernews",
                            "source_url": url or f"https://news.ycombinator.com/item?id={story_id}",
                            "author": story.get("by", "Unknown"),
                            "created_at": datetime.fromtimestamp(story.get("time", 0)),
                            "points": story.get("score", 0),
                        })
                except Exception as e:
                    continue
        
        except Exception as e:
            print(f"Error fetching Hacker News: {e}")
        
        return stories


class DevpostFetcher:
    """Fetch data from Devpost (hackathons and projects)"""
    
    def __init__(self):
        self.base_url = "https://www.devpost.com/api/v2"
    
    def fetch_hackathons(self) -> List[Dict]:
        """Fetch upcoming hackathons"""
        hackathons = []
        try:
            # Devpost API for hackathons
            url = "https://www.devpost.com/api/v2/hackathons"
            params = {
                "filter": "upcoming",
                "per_page": 20
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            for hackathon in data.get("hackathons", []):
                hackathons.append({
                    "title": hackathon.get("title", ""),
                    "description": hackathon.get("description", ""),
                    "source": "devpost_hackathons",
                    "source_url": hackathon.get("url", ""),
                    "author": hackathon.get("organization_name", ""),
                    "created_at": datetime.fromisoformat(hackathon.get("created_at", "").replace("Z", "+00:00")),
                    "trend_type": "hackathon",
                })
        except Exception as e:
            print(f"Error fetching Devpost hackathons: {e}")
        
        return hackathons


class GeneralDataFetcher:
    """General-purpose data fetcher using public APIs"""
    
    def get_mock_leads(self) -> List[Dict]:
        """Return mock leads for demonstration"""
        return [
            {
                "title": "We're hiring for our AI/ML team - 5 positions",
                "description": "We're a fast-growing SaaS startup in the AI data engineering space. We're looking to expand our team and need experienced ML engineers, data engineers, and software engineers. Our platform helps enterprises integrate and manage their data pipelines using AI.",
                "source": "reddit_r_startups",
                "source_url": "https://www.reddit.com/r/startups/comments/example1/",
                "author": "tech_founder",
                "created_at": datetime.now() - timedelta(hours=2),
            },
            {
                "title": "Salesforce CRM Implementation - Looking for experienced consultants",
                "description": "Our company needs help implementing Salesforce CRM for our enterprise operations. We're a mid-size financial services firm with complex requirements. Looking for consultants with 5+ years of Salesforce implementation experience.",
                "source": "reddit_r_BusinessIntelligence",
                "source_url": "https://www.reddit.com/r/BusinessIntelligence/comments/example2/",
                "author": "enterprise_buyer",
                "created_at": datetime.now() - timedelta(hours=4),
            },
            {
                "title": "YCombinator Batch S26 - AI Company Looking For Integration Partners",
                "description": "Just got accepted to YC! Our AI-powered financial forecasting tool is looking for integration partners. We work with enterprise companies in the finance sector and are looking to integrate with leading ERP and CRM systems.",
                "source": "hackernews",
                "source_url": "https://news.ycombinator.com/item?id=37841234",
                "author": "startup_founder",
                "created_at": datetime.now() - timedelta(hours=6),
            },
            {
                "title": "HRM Software Seeking Cloud Infrastructure Support",
                "description": "We develop HR management software and are scaling to support 10k+ companies. We need cloud architects and DevOps engineers to help us scale our infrastructure on AWS. This is a long-term opportunity.",
                "source": "reddit_r_webdev",
                "source_url": "https://www.reddit.com/r/webdev/comments/example4/",
                "author": "tech_lead",
                "created_at": datetime.now() - timedelta(hours=8),
            },
            {
                "title": "Data Engineering Platform Startup Seeks Enterprise Partnerships",
                "description": "We've built a no-code data engineering platform targeting mid-market companies. Currently struggling to find enterprise customers. Looking for partnerships with consulting firms and system integrators.",
                "source": "reddit_r_datascience",
                "source_url": "https://www.reddit.com/r/datascience/comments/example5/",
                "author": "data_startup",
                "created_at": datetime.now() - timedelta(hours=10),
            },
        ]
    
    def get_mock_trends(self) -> List[Dict]:
        """Return mock trends/events for demonstration"""
        return [
            {
                "title": "AI/ML Hackathon 2024 - $100k Prize Pool",
                "description": "Join the biggest AI hackathon of 2024! Build innovative AI solutions and compete for $100,000 in prizes. Mentorship from leading AI companies.",
                "trend_type": "hackathon",
                "industry": "ai",
                "source": "devpost",
                "source_url": "https://www.devpost.com/hackathons/ai-2024",
                "date": datetime.now() + timedelta(days=30),
                "skill_area": "AI, Machine Learning, Python",
            },
            {
                "title": "Salesforce World 2024 - San Francisco",
                "description": "Attend the world's largest cloud computing conference. Learn about the latest in CRM, marketing cloud, and enterprise solutions.",
                "trend_type": "conference",
                "industry": "salesforce",
                "source": "salesforce.com",
                "source_url": "https://www.salesforce.com/events/",
                "date": datetime.now() + timedelta(days=45),
                "skill_area": "Salesforce Administration, Development, Cloud",
            },
            {
                "title": "Data Engineering Workshop - Advanced Analytics",
                "description": "Learn cutting-edge data engineering techniques. Topics include stream processing, data warehousing, and real-time analytics.",
                "trend_type": "workshop",
                "industry": "data engineering",
                "source": "coursera",
                "source_url": "https://www.coursera.org/",
                "date": datetime.now() + timedelta(days=14),
                "skill_area": "Data Engineering, SQL, Python, Spark",
            },
            {
                "title": "Cybersecurity Bootcamp - CompTIA Security+",
                "description": "Intensive 12-week bootcamp covering cybersecurity fundamentals and advanced threat management.",
                "trend_type": "bootcamp",
                "industry": "cybersecurity",
                "source": "coursera",
                "source_url": "https://www.coursera.org/",
                "date": datetime.now() + timedelta(days=7),
                "skill_area": "Cybersecurity, Network Security, Compliance",
            },
        ]

def get_all_fetchers_data() -> tuple:
    """Get data from all fetchers"""
    reddit_fetcher = RedditFetcher()
    hackernews_fetcher = HackerNewsFetcher()
    general_fetcher = GeneralDataFetcher()
    
    all_leads = []
    all_trends = []
    
    # Fetch real Reddit data
    try:
        reddit_posts = reddit_fetcher.fetch_all_subreddits()
        all_leads.extend(reddit_posts)
        print(f"✓ Fetched {len(reddit_posts)} posts from Reddit")
    except Exception as e:
        print(f"⚠️  Reddit fetch failed: {e}")
    
    # Fetch real Hacker News data
    try:
        hn_stories = hackernews_fetcher.fetch_top_stories()
        all_leads.extend(hn_stories)
        print(f"✓ Fetched {len(hn_stories)} stories from Hacker News")
    except Exception as e:
        print(f"⚠️  Hacker News fetch failed: {e}")
    
    # Get demo trends
    try:
        demo_trends = general_fetcher.get_mock_trends()
        all_trends.extend(demo_trends)
        print(f"✓ Loaded {len(demo_trends)} demo trends")
    except Exception as e:
        print(f"⚠️  Trends load failed: {e}")
    
    print(f"📊 Total leads collected: {len(all_leads)}")
    return all_leads, all_trends
