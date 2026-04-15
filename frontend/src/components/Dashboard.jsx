import React from 'react';
import { BarChart, Bar, LineChart, Line, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import './Dashboard.css';

function Dashboard({ stats, onManualFetch }) {
  if (!stats) {
    return (
      <div className="dashboard loading">
        <div className="spinner">Loading dashboard...</div>
      </div>
    );
  }

  // Prepare data for charts
  const industryData = Object.entries(stats.leads_by_industry).map(([name, value]) => ({
    name,
    value
  }));

  const sourceData = Object.entries(stats.leads_by_source).map(([name, value]) => ({
    name: name.replace('reddit_r_', 'r/').replace('_', ' '),
    value
  }));

  const COLORS = [
    '#667eea', '#764ba2', '#f093fb', '#4facfe', '#00f2fe',
    '#43e97b', '#fa709a', '#fee140', '#30b0fe', '#a8edea'
  ];

  return (
    <div className="dashboard">
      <div className="stats-grid">
        <div className="stat-card stat-primary">
          <div className="stat-icon">💼</div>
          <div className="stat-content">
            <h3>Total Leads</h3>
            <p className="stat-value">{stats.total_leads}</p>
            <span className="stat-label">Potential clients identified</span>
          </div>
        </div>

        <div className="stat-card stat-success">
          <div className="stat-icon">⭐</div>
          <div className="stat-content">
            <h3>High Quality Leads</h3>
            <p className="stat-value">{stats.high_confidence_leads}</p>
            <span className="stat-label">Confidence score ≥ 0.7</span>
          </div>
        </div>

        <div className="stat-card stat-info">
          <div className="stat-icon">📈</div>
          <div className="stat-content">
            <h3>Avg. Confidence</h3>
            <p className="stat-value">{(stats.avg_confidence_score * 100).toFixed(1)}%</p>
            <span className="stat-label">Quality indicator</span>
          </div>
        </div>

        <div className="stat-card stat-warning">
          <div className="stat-icon">🎯</div>
          <div className="stat-content">
            <h3>Upcoming Events</h3>
            <p className="stat-value">{stats.trends_count}</p>
            <span className="stat-label">Hackathons & workshops</span>
          </div>
        </div>
      </div>

      <div className="charts-grid">
        <div className="chart-container">
          <h3>Leads by Industry</h3>
          {industryData.length > 0 ? (
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={industryData}>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,0,0,0.1)" />
                <XAxis dataKey="name" angle={-45} textAnchor="end" height={100} />
                <YAxis />
                <Tooltip 
                  contentStyle={{
                    background: 'rgba(255,255,255,0.95)',
                    border: 'none',
                    borderRadius: '8px',
                    boxShadow: '0 4px 12px rgba(0,0,0,0.1)'
                  }}
                />
                <Bar dataKey="value" fill="#667eea" radius={[8, 8, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          ) : (
            <p className="no-data">No data available</p>
          )}
        </div>

        <div className="chart-container">
          <h3>Leads by Source</h3>
          {sourceData.length > 0 ? (
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={sourceData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, value }) => `${name}: ${value}`}
                  outerRadius={80}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {sourceData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip 
                  contentStyle={{
                    background: 'rgba(255,255,255,0.95)',
                    border: 'none',
                    borderRadius: '8px'
                  }}
                />
              </PieChart>
            </ResponsiveContainer>
          ) : (
            <p className="no-data">No data available</p>
          )}
        </div>
      </div>

      <div className="info-section">
        <h3>📊 System Information</h3>
        <div className="info-grid">
          <div className="info-item">
            <span className="info-label">Data Sources:</span>
            <span className="info-value">Reddit, Hacker News, Devpost, GDN</span>
          </div>
          <div className="info-item">
            <span className="info-label">Update Frequency:</span>
            <span className="info-value">Every 30 minutes (automatic)</span>
          </div>
          <div className="info-item">
            <span className="info-label">Industries Tracked:</span>
            <span className="info-value">IT, Software, Salesforce, HRM, Finance, AI, Data Engineering</span>
          </div>
          <div className="info-item">
            <span className="info-label">Confidence Threshold:</span>
            <span className="info-value">≥ 0.50 for display</span>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
