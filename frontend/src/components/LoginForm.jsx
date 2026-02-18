import React, { useState } from 'react';

const LoginForm = ({ onJoin }) => {
  const [username, setUsername] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    
    const trimmedUsername = username.trim();
    
    // Validation
    if (trimmedUsername.length < 3) {
      setError('Username must be at least 3 characters');
      return;
    }
    
    if (trimmedUsername.length > 20) {
      setError('Username must be less than 20 characters');
      return;
    }
    
    // Clear error and call parent function
    setError('');
    onJoin(trimmedUsername);
  };

  return (
    <div className="login-screen">
      <div className="login-container">
        <div className="login-header">
          <h1>💬 Real-Time Chat</h1>
          <p>Enter your username to start chatting</p>
        </div>
        
        <form onSubmit={handleSubmit} className="login-form">
          <input
            type="text"
            placeholder="Enter username..."
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            className="login-input"
            maxLength={20}
            autoFocus
          />
          
          {error && <p className="error-message">{error}</p>}
          
          <button type="submit" className="login-button">
            Join Chat
          </button>
        </form>
        
        <div className="login-footer">
          <p>✨ Built with React, FastAPI & Socket.IO</p>
        </div>
      </div>
    </div>
  );
};

export default LoginForm;