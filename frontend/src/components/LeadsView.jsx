import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './LeadsView.css';

const API_URL = 'http://localhost:8000/api';

function LeadsView() {
  const [leads, setLeads] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState({ industry: '', source: '', minScore: 0.5 });
  const [expandedId, setExpandedId] = useState(null);

  useEffect(() => {
    fetchLeads();
    const interval = setInterval(fetchLeads, 30000);
    return () => clearInterval(interval);
  }, [filter]);

  const fetchLeads = async () => {
    try {
      setLoading(true);
      const params = new URLSearchParams();
      params.append('limit', 100);
      if (filter.industry) params.append('industry', filter.industry);
      if (filter.source) params.append('source', filter.source);
      params.append('min_score', filter.minScore);

      const response = await axios.get(`${API_URL}/leads?${params}`);
      setLeads(response.data);
    } catch (error) {
      console.error('Error fetching leads:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleArchive = async (leadId) => {
    try {
      await axios.post(`${API_URL}/leads/${leadId}/archive`);
      setLeads(leads.filter(l => l.id !== leadId));
    } catch (error) {
      console.error('Error archiving lead:', error);
    }
  };

  const getConfidenceColor = (score) => {
    if (score >= 0.8) return '#43e97b';
    if (score >= 0.7) return '#4facfe';
    if (score >= 0.6) return '#fee140';
    return '#fa709a';
  };

  const getSourceBadgeColor = (source) => {
    const colors = {
      'reddit_r_startups': '#FF4500',
      'reddit_r_programming': '#FF6B6B',
      'hackernews': '#FF6600',
      'devpost': '#667eea',
      'gdn': '#764ba2',
    };
    return colors[source] || '#999';
  };

  return (
    <div className="leads-view">
      <div className="filters-section">
        <h3>🔍 Filter Leads</h3>
        <div className="filters">
          <input
            type="text"
            placeholder="Filter by industry..."
            value={filter.industry}
            onChange={(e) => setFilter({ ...filter, industry: e.target.value })}
            className="filter-input"
          />
          <input
            type="text"
            placeholder="Filter by source..."
            value={filter.source}
            onChange={(e) => setFilter({ ...filter, source: e.target.value })}
            className="filter-input"
          />
          <select 
            value={filter.minScore} 
            onChange={(e) => setFilter({ ...filter, minScore: parseFloat(e.target.value) })}
            className="filter-select"
          >
            <option value="0">All Scores</option>
            <option value="0.5">Score ≥ 0.50</option>
            <option value="0.6">Score ≥ 0.60</option>
            <option value="0.7">Score ≥ 0.70</option>
            <option value="0.8">Score ≥ 0.80</option>
          </select>
        </div>
      </div>

      {loading && <div className="loading">Loading leads...</div>}

      <div className="leads-list">
        {leads.length === 0 && !loading ? (
          <div className="no-leads">
            <p>No leads found matching your filters.</p>
          </div>
        ) : (
          leads.map(lead => (
            <div key={lead.id} className="lead-card">
              <div className="lead-header">
                <div className="lead-title-section">
                  <h3>{lead.title}</h3>
                  <div className="lead-badges">
                    <span 
                      className="badge industry-badge"
                      style={{ background: `${getSourceBadgeColor(lead.source)}30`, color: getSourceBadgeColor(lead.source) }}
                    >
                      {lead.industry}
                    </span>
                    <span 
                      className="badge source-badge"
                      style={{ background: `${getSourceBadgeColor(lead.source)}30`, color: getSourceBadgeColor(lead.source) }}
                    >
                      {lead.source.replace('reddit_r_', 'r/')}
                    </span>
                    <span className="badge type-badge">
                      {lead.lead_type.toUpperCase()}
                    </span>
                  </div>
                </div>
                <div className="lead-score">
                  <div 
                    className="confidence-meter"
                    style={{ background: getConfidenceColor(lead.confidence_score) }}
                  >
                    {(lead.confidence_score * 100).toFixed(0)}%
                  </div>
                </div>
              </div>

              <div className="lead-content">
                <p className="lead-description">
                  {lead.description.substring(0, 200)}
                  {lead.description.length > 200 && '...'}
                </p>
              </div>

              <div className="lead-meta">
                <span>👤 {lead.author}</span>
                <span>📅 {new Date(lead.created_at).toLocaleDateString()}</span>
                {lead.keywords_matched && (
                  <span>🏷️ {lead.keywords_matched.split(',').slice(0, 3).join(', ')}</span>
                )}
              </div>

              <div className="lead-actions">
                <a 
                  href={lead.source_url} 
                  target="_blank" 
                  rel="noopener noreferrer"
                  className="action-btn primary"
                >
                  View Source ↗
                </a>
                <button 
                  onClick={() => handleArchive(lead.id)}
                  className="action-btn secondary"
                >
                  Archive
                </button>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default LeadsView;
