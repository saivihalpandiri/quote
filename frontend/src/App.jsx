import { useState } from 'react';
import axios from 'axios';
import './index.css';

const API_URL = 'http://localhost:8000/api/v1';

function App() {
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [token, setToken] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [quoteData, setQuoteData] = useState({
    customer_name: '',
    customer_email: '',
    kw_size: '',
    structure_cost: 0,
    discount_percent: 0,
  });
  const [loading, setLoading] = useState(false);
  const [generatedQuote, setGeneratedQuote] = useState(null);

  const handleLogin = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const formData = new URLSearchParams();
      formData.append('username', email);
      formData.append('password', password);
      
      const res = await axios.post(`${API_URL}/auth/login`, formData, {
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
      });
      setToken(res.data.access_token);
      setIsLoggedIn(true);
    } catch (err) {
      alert('Login failed. Did you create a user first?');
    }
    setLoading(false);
  };

  const handleGenerateQuote = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const payload = {
        ...quoteData,
        kw_size: parseFloat(quoteData.kw_size),
        structure_cost: parseFloat(quoteData.structure_cost),
        discount_percent: parseFloat(quoteData.discount_percent),
        optional_items: []
      };
      const res = await axios.post(`${API_URL}/quotes/`, payload, {
        headers: { Authorization: `Bearer ${token}` }
      });
      setGeneratedQuote(res.data);
    } catch (err) {
      alert(err.response?.data?.detail || 'Error generating quote');
    }
    setLoading(false);
  };

  if (!isLoggedIn) {
    return (
      <div className="app-container" style={{ maxWidth: '400px', margin: '10vh auto' }}>
        <div className="card">
          <h2 className="gradient-text" style={{ marginBottom: '1.5rem', textAlign: 'center' }}>Solar Quote MS</h2>
          <form onSubmit={handleLogin}>
            <div className="form-group">
              <label>Email</label>
              <input 
                type="email" 
                className="form-control" 
                value={email} 
                onChange={(e) => setEmail(e.target.value)} 
                required 
              />
            </div>
            <div className="form-group">
              <label>Password</label>
              <input 
                type="password" 
                className="form-control" 
                value={password} 
                onChange={(e) => setPassword(e.target.value)} 
                required 
              />
            </div>
            <button type="submit" className="btn btn-primary" style={{ width: '100%' }} disabled={loading}>
              {loading ? 'Authenticating...' : 'Sign In'}
            </button>
          </form>
        </div>
      </div>
    );
  }

  return (
    <div className="app-container">
      <header className="header">
        <h1 className="gradient-text">Solar Quote Generation</h1>
        <button className="btn" onClick={() => setIsLoggedIn(false)} style={{ background: 'transparent', color: 'var(--text-muted)' }}>Logout</button>
      </header>
      
      <div className="grid">
        <div className="card">
          <h3 style={{ marginBottom: '1rem' }}>Create New Quote</h3>
          <form onSubmit={handleGenerateQuote}>
            <div className="form-group">
              <label>Customer Name</label>
              <input type="text" className="form-control" required 
                onChange={(e) => setQuoteData({...quoteData, customer_name: e.target.value})} />
            </div>
            <div className="form-group">
              <label>Customer Email</label>
              <input type="email" className="form-control" required
                onChange={(e) => setQuoteData({...quoteData, customer_email: e.target.value})} />
            </div>
            <div className="form-group">
              <label>System Size (kW)</label>
              <input type="number" step="0.1" className="form-control" required
                onChange={(e) => setQuoteData({...quoteData, kw_size: e.target.value})} />
            </div>
            <div className="form-group">
              <label>Structure Cost ($)</label>
              <input type="number" className="form-control"
                onChange={(e) => setQuoteData({...quoteData, structure_cost: e.target.value})} />
            </div>
            <div className="form-group">
              <label>Discount (%)</label>
              <input type="number" step="0.1" className="form-control"
                onChange={(e) => setQuoteData({...quoteData, discount_percent: e.target.value})} />
            </div>
            <button type="submit" className="btn btn-primary" style={{ width: '100%' }} disabled={loading}>
              {loading ? 'Generating...' : 'Generate Quote'}
            </button>
          </form>
        </div>

        {generatedQuote && (
          <div className="card" style={{ border: '1px solid var(--secondary)' }}>
            <h3 style={{ color: 'var(--secondary)', marginBottom: '1rem' }}>Quote Generated Successfully!</h3>
            <div style={{ display: 'grid', gap: '0.5rem', marginBottom: '1.5rem', color: 'var(--text-muted)' }}>
              <p>Requested format SOL-YYYYMMDD-XXXX:</p>
              <p><strong style={{color:'var(--text-main)'}}>Quote #:</strong> {generatedQuote.quote_number}</p>
              <p><strong style={{color:'var(--text-main)'}}>Final Amount:</strong> ${generatedQuote.final_amount.toFixed(2)}</p>
              <p><strong style={{color:'var(--text-main)'}}>Annual Savings:</strong> ${generatedQuote.annual_savings.toFixed(2)}</p>
              <p><strong style={{color:'var(--text-main)'}}>Payback:</strong> {generatedQuote.payback_period.toFixed(1)} years</p>
            </div>
            <a 
              href={`http://localhost:8000/${generatedQuote.pdf_path}`} 
              target="_blank" 
              rel="noreferrer"
              className="btn btn-success" 
              style={{ width: '100%', textDecoration: 'none' }}
            >
              Download PDF Report
            </a>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
