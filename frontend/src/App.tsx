import React, { useState } from 'react';
import Dashboard from './components/Dashboard';
import IncidentTriage from './components/IncidentTriage';

function App() {
  const [activeAlert, setActiveAlert] = useState<string | null>(null);

  const simulateAlert = () => {
    // A simulated webhook payload arriving from PagerDuty
    setActiveAlert("CRITICAL ALERTS - High Latency on Orders Database! P99 > 5s.");
  }

  return (
    <div className="app-container">
      <aside className="sidebar">
        <h2 className="title-glow">AI Copilot</h2>
        <nav style={{display: 'flex', flexDirection: 'column', gap: '10px', marginTop: '20px'}}>
          <div style={{color: 'var(--text-accent)'}}>Dashboard</div>
          <div style={{color: 'var(--text-secondary)'}}>Past Incidents</div>
          <div style={{color: 'var(--text-secondary)'}}>Runbooks</div>
          <div style={{color: 'var(--text-secondary)'}}>Settings</div>
        </nav>
      </aside>
      
      <main className="main-content">
        <header className="header">
          <div>
            <h1>Incident Response Assistant</h1>
            <p style={{color: 'var(--text-secondary)', marginTop: '8px'}}>Real-time RAG over historic PagerDuty & Slack data</p>
          </div>
          <button 
            className="btn-primary" 
            onClick={() => activeAlert ? setActiveAlert(null) : simulateAlert()}
          >
            {activeAlert ? "Resolve Alert" : "Simulate PagerDuty Alert"}
          </button>
        </header>

        {activeAlert ? (
           <IncidentTriage alertText={activeAlert} />
        ) : (
           <Dashboard />
        )}
      </main>
    </div>
  );
}

export default App;
