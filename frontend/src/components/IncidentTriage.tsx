import React, { useState, useEffect } from 'react';
import axios from 'axios';

interface IncidentTriageProps {
  alertText: string;
}

export default function IncidentTriage({ alertText }: IncidentTriageProps) {
  const [loading, setLoading] = useState(true);
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    // Call our local FastAPI backend
    axios.post('http://localhost:8000/api/alerts/simulate', {
      alert_text: alertText
    })
    .then(res => {
      setData(res.data);
      setLoading(false);
    })
    .catch(err => {
      console.error(err);
      // Fallback for demo purposes if backend isn't awake
      setData({
        root_cause_analysis: "FastAPI Backend is down or unreachable. Please start the backend.",
        suggested_steps: ["Run `cd backend && source venv/bin/activate`", "Run `uvicorn main:app --reload`", "Refresh this page."],
        similar_incidents: ["Backend Missing"],
        raw_context: []
      });
      setLoading(false);
    });
  }, [alertText]);

  return (
    <div className="dashboard-grid">
      <div className="glass-panel ai-triage-card">
        <h2 style={{display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '20px'}}>
          <span style={{color: 'var(--danger)'}}>🚨 ACTIVE ALERT</span> 
        </h2>
        <div style={{padding: '16px', background: 'rgba(239, 68, 68, 0.1)', borderRadius: '8px', border: '1px solid rgba(239,68,68,0.2)', marginBottom: '24px'}}>
          <strong style={{color: '#f8fafc', fontSize: '1.1rem'}}>{alertText}</strong>
        </div>

        <h3 style={{color: 'var(--text-accent)', marginBottom: '16px'}}>AI Triage & Remediation</h3>
        {loading ? (
          <div style={{padding: '40px', textAlign: 'center'}}>
            <div className="loader"></div>
            <p style={{marginTop: '16px', color: 'var(--text-secondary)'}}>Analyzing past PagerDuty and Slack threads...</p>
          </div>
        ) : (
          <div>
            <p style={{marginBottom: '24px', lineHeight: '1.6'}}>{data.root_cause_analysis}</p>
            
            <h4 style={{marginBottom: '12px'}}>Suggested Steps:</h4>
            <div style={{marginBottom: '24px'}}>
               {data.suggested_steps.map((step: string, idx: number) => (
                 <div key={idx} className="triage-step">{step}</div>
               ))}
            </div>

            {data.similar_incidents && data.similar_incidents.length > 0 && (
              <div>
                <h4 style={{marginBottom: '12px'}}>Referenced Similar Incidents:</h4>
                <div style={{display: 'flex', gap: '10px'}}>
                  {data.similar_incidents.map((t: string) => (
                    <span key={t} className="badge warning">{t}</span>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}
      </div>

      <div className="glass-panel">
        <h2 style={{marginBottom: '20px'}}>Retrieved RAG Context (Debug)</h2>
        {loading ? (
            <div style={{color: 'var(--text-secondary)'}}>Waiting for backend generation...</div>
        ) : (
          <div style={{display: 'flex', flexDirection: 'column', gap: '16px', maxHeight: '500px', overflowY: 'auto', paddingRight: '10px'}}>
             {data.raw_context && data.raw_context.map((ctx: any, idx: number) => (
               <div key={idx} style={{padding: '12px', background: 'rgba(0,0,0,0.2)', borderRadius: '8px', fontSize: '0.85rem', border: '1px solid var(--border-color)'}}>
                 <div style={{color: 'var(--text-accent)', marginBottom: '8px', fontWeight: 'bold'}}>{ctx.metadata.type}</div>
                 <div style={{color: 'var(--text-secondary)'}}>{ctx.content}</div>
               </div>
             ))}
             {(!data.raw_context || data.raw_context.length === 0) && (
               <div style={{color: 'var(--text-secondary)'}}>No relevant context found.</div>
             )}
          </div>
        )}
      </div>
    </div>
  );
}
