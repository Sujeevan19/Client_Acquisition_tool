import React, { useState, useEffect } from 'react';
import './App.css';
import Dashboard from './components/Dashboard';
import LeadsView from './components/LeadsView';
import TrendsView from './components/TrendsView';
import axios from 'axios';

const API_URL = 'http://localhost:8000/api';

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchStats();
    const interval = setInterval(fetchStats, 30000); // Refresh every 30 seconds
    return () => clearInterval(interval);
  }, []);

  const fetchStats = async () => {
    try {
      const response = await axios.get(`${API_URL}/stats`);
      setStats(response.data);
    } catch (error) {
      console.error('Error fetching stats:', error);
    }
  };

  const handleManualRefresh = async () => {
    setLoading(true);
    try {
      await axios.get(`${API_URL}/manual-fetch`);
      await fetchStats();
    } catch (error) {
      console.error('Error refreshing data:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <div className="logo-section">
            <div className="logo">🎯</div>
            <div className="brand">
              <h1>Client Acquisition Tool</h1>
              <p>Real-time Lead & Opportunity Identification</p>
            </div>
          </div>
          <button 
            className="refresh-btn"
            onClick={handleManualRefresh}
            disabled={loading}
          >
            {loading ? '⏳ Refreshing...' : '🔄 Refresh Now'}
          </button>
        </div>
      </header>

      <nav className="app-nav">
        <button 
          className={`nav-btn ${activeTab === 'dashboard' ? 'active' : ''}`}
          onClick={() => setActiveTab('dashboard')}
        >
          📊 Dashboard
        </button>
        <button 
          className={`nav-btn ${activeTab === 'leads' ? 'active' : ''}`}
          onClick={() => setActiveTab('leads')}
        >
          💼 Leads
        </button>
        <button 
          className={`nav-btn ${activeTab === 'trends' ? 'active' : ''}`}
          onClick={() => setActiveTab('trends')}
        >
          📈 Trends & Events
        </button>
      </nav>

      <main className="app-main">
        {activeTab === 'dashboard' && <Dashboard stats={stats} onManualFetch={handleManualRefresh} />}
        {activeTab === 'leads' && <LeadsView />}
        {activeTab === 'trends' && <TrendsView />}
      </main>

      <footer className="app-footer">
        <p>Client Acquisition Tool v1.0 | Last updated: {new Date().toLocaleTimeString()}</p>
      </footer>
    </div>
  );
}

export default App;
