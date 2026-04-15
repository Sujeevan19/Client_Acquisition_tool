import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './TrendsView.css';

const API_URL = 'http://localhost:8000/api';

function TrendsView() {
  const [trends, setTrends] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState({ type: '', industry: '' });

  useEffect(() => {
    fetchTrends();
    const interval = setInterval(fetchTrends, 30000);
    return () => clearInterval(interval);
  }, [filter]);

  const fetchTrends = async () => {
    try {
      setLoading(true);
      const params = new URLSearchParams();
      params.append('limit', 50);
      if (filter.type) params.append('trend_type', filter.type);
      if (filter.industry) params.append('industry', filter.industry);

      const response = await axios.get(`${API_URL}/trends?${params}`);
      setTrends(response.data);
    } catch (error) {
      console.error('Error fetching trends:', error);
    } finally {
      setLoading(false);
    }
  };

  const getTrendIcon = (type) => {
    const icons = {
      'hackathon': '🏆',
      'workshop': '🎓',
      'conference': '🎤',
      'webinar': '💻',
      'bootcamp': '📚',
      'meetup': '👥',
      'summit': '⛰️',
      'news': '📰',
    };
    return icons[type] || '📌';
  };

  const getTrendColor = (type) => {
    const colors = {
      'hackathon': '#667eea',
      'workshop': '#764ba2',
      'conference': '#f093fb',
      'webinar': '#4facfe',
      'bootcamp': '#43e97b',
      'meetup': '#fa709a',
      'summit': '#fee140',
      'news': '#00f2fe',
    };
    return colors[type] || '#999';
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    const today = new Date();
    const diffTime = date - today;
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));

    if (diffDays < 0) {
      return `${Math.abs(diffDays)} days ago`;
    } else if (diffDays === 0) {
      return 'Today';
    } else if (diffDays === 1) {
      return 'Tomorrow';
    } else if (diffDays <= 7) {
      return `In ${diffDays} days`;
    } else {
      return date.toLocaleDateString();
    }
  };

  return (
    <div className="trends-view">
      <div className="filters-section">
        <h3>🎯 Filter Trends & Events</h3>
        <div className="filters">
          <select 
            value={filter.type} 
            onChange={(e) => setFilter({ ...filter, type: e.target.value })}
            className="filter-select"
          >
            <option value="">All Types</option>
            <option value="hackathon">🏆 Hackathons</option>
            <option value="workshop">🎓 Workshops</option>
            <option value="conference">🎤 Conferences</option>
            <option value="webinar">💻 Webinars</option>
            <option value="bootcamp">📚 Bootcamps</option>
            <option value="meetup">👥 Meetups</option>
          </select>
          <input
            type="text"
            placeholder="Filter by industry/skill..."
            value={filter.industry}
            onChange={(e) => setFilter({ ...filter, industry: e.target.value })}
            className="filter-input"
          />
        </div>
      </div>

      {loading && <div className="loading">Loading trends...</div>}

      <div className="trends-grid">
        {trends.length === 0 && !loading ? (
          <div className="no-trends">
            <p>No trends found matching your filters.</p>
          </div>
        ) : (
          trends.map(trend => (
            <div 
              key={trend.id} 
              className="trend-card"
              style={{ borderLeftColor: getTrendColor(trend.trend_type) }}
            >
              <div className="trend-header">
                <div className="trend-icon-title">
                  <span className="trend-icon">{getTrendIcon(trend.trend_type)}</span>
                  <h3>{trend.title}</h3>
                </div>
                <span 
                  className="trend-type-badge"
                  style={{ background: `${getTrendColor(trend.trend_type)}20`, color: getTrendColor(trend.trend_type) }}
                >
                  {trend.trend_type.toUpperCase()}
                </span>
              </div>

              <p className="trend-description">
                {trend.description}
              </p>

              <div className="trend-meta">
                <div className="meta-item">
                  <span className="meta-label">📅 Date:</span>
                  <span className="meta-value">
                    {formatDate(trend.date)}
                  </span>
                </div>
                <div className="meta-item">
                  <span className="meta-label">🏢 Industry:</span>
                  <span className="meta-value">{trend.industry || 'General'}</span>
                </div>
                {trend.skill_area && (
                  <div className="meta-item">
                    <span className="meta-label">🎯 Skills:</span>
                    <span className="meta-value">{trend.skill_area}</span>
                  </div>
                )}
              </div>

              <a 
                href={trend.source_url} 
                target="_blank" 
                rel="noopener noreferrer"
                className="trend-link"
              >
                Learn More ↗
              </a>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default TrendsView;
