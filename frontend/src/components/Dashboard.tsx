import React from 'react';

const mockRecentIncidents = [
  { id: 'INC-003', title: 'Redis Cache OOM Crash', status: 'Resolved', time: '2 hours ago', severity: 'P2' },
  { id: 'INC-002', title: 'Payment API Gateway 502', status: 'Resolved', time: '1 week ago', severity: 'P2' },
  { id: 'INC-001', title: 'High Latency on Orders', status: 'Resolved', time: '1 month ago', severity: 'P1' }
];

export default function Dashboard() {
  return (
    <div>
      <div className="metric-grid">
        <div className="glass-panel metric-card">
          <h3>Active Incidents</h3>
          <div className="value" style={{color: 'var(--success)'}}>0</div>
        </div>
        <div className="glass-panel metric-card">
          <h3>MTTR (Last 30d)</h3>
          <div className="value">42m</div>
        </div>
        <div className="glass-panel metric-card">
          <h3>AI Assisted Res</h3>
          <div className="value">100%</div>
        </div>
      </div>

      <div className="glass-panel">
        <h2 style={{marginBottom: '20px'}}>Recent Incidents History</h2>
        <div>
          {mockRecentIncidents.map(inc => (
            <div key={inc.id} className="incident-item">
              <div>
                <div style={{fontWeight: 600, display: 'flex', alignItems: 'center', gap: '10px'}}>
                  {inc.id}: {inc.title} <span className="badge danger">{inc.severity}</span>
                </div>
                <div style={{fontSize: '0.85rem', color: 'var(--text-secondary)', marginTop: '4px'}}>
                  {inc.time}
                </div>
              </div>
              <span className="badge success">{inc.status}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
