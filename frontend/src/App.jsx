import { useState } from 'react';
import './App.css';

function App() {
  const [name, setName] = useState('');
  const [response, setResponse] = useState('');
  const [loading, setLoading] = useState(false);

  const sendGreeting = async () => {
    if (!name.trim()) {
      alert('Please enter your name!');
      return;
    }

    setLoading(true);
    setResponse('');

    try {
      const res = await fetch('http://localhost:8000', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ name: name }),
      });

      const data = await res.json();
      setResponse(data.message);
    } catch (error) {
      setResponse('Error: Could not connect to server. Is it running?');
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      sendGreeting();
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>🚀 React + Django + gRPC Demo</h1>
        <p>Enter your name to receive a greeting from the backend!</p>
        
        <div style={{ marginTop: '30px' }}>
          <input
            type="text"
            value={name}
            onChange={(e) => setName(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="Enter your name"
            style={{
              padding: '12px 20px',
              fontSize: '16px',
              borderRadius: '5px',
              border: '2px solid #61dafb',
              marginRight: '10px',
              minWidth: '250px',
              color: '#000'
            }}
          />
          <button 
            onClick={sendGreeting}
            disabled={loading}
            style={{
              padding: '12px 30px',
              fontSize: '16px',
              borderRadius: '5px',
              border: 'none',
              backgroundColor: loading ? '#999' : '#61dafb',
              color: '#282c34',
              cursor: loading ? 'not-allowed' : 'pointer',
              fontWeight: 'bold'
            }}
          >
            {loading ? '⏳ Sending...' : '📨 Send Greeting'}
          </button>
        </div>

        {response && (
          <div style={{
            marginTop: '30px',
            padding: '20px',
            backgroundColor: '#1e3a1e',
            borderRadius: '10px',
            border: '2px solid #4caf50',
            maxWidth: '600px'
          }}>
            <h2 style={{ color: '#4caf50', margin: '0' }}>✅ Response from Server:</h2>
            <p style={{ fontSize: '20px', margin: '10px 0 0 0' }}>{response}</p>
          </div>
        )}
      </header>
    </div>
  );
}

export default App;