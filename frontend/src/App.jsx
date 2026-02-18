import React, { useState, useEffect } from 'react';
import Signup from './components/Signup';
import Signin from './components/Signin';
import Chat from './components/Chat';
import './App.css';

function App() {
  const [currentView, setCurrentView] = useState('signin'); // 'signin', 'signup', 'chat'
  const [username, setUsername] = useState('');
  const [email, setEmail] = useState('');
  const [isAuthenticated, setIsAuthenticated] = useState(false);

  // Check if user is already authenticated on mount
  useEffect(() => {
    const token = localStorage.getItem('token');
    const storedUsername = localStorage.getItem('username');
    const storedEmail = localStorage.getItem('email');

    if (token && storedUsername) {
      setUsername(storedUsername);
      setEmail(storedEmail || '');
      setIsAuthenticated(true);
      setCurrentView('chat');
    }
  }, []);

  const handleAuthSuccess = (data) => {
    setUsername(data.username);
    setEmail(data.email);
    setIsAuthenticated(true);
    setCurrentView('chat');
  };

  const handleLeave = () => {
    setUsername('');
    setEmail('');
    setIsAuthenticated(false);
    setCurrentView('signin');
  };

  const switchToSignup = () => {
    setCurrentView('signup');
  };

  const switchToSignin = () => {
    setCurrentView('signin');
  };

  return (
    <div className="App">
      {currentView === 'signin' && (
        <Signin 
          onSuccess={handleAuthSuccess} 
          onSwitchToSignup={switchToSignup}
        />
      )}
      
      {currentView === 'signup' && (
        <Signup 
          onSuccess={handleAuthSuccess} 
          onSwitchToSignin={switchToSignin}
        />
      )}
      
      {currentView === 'chat' && isAuthenticated && (
        <Chat username={username} onLeave={handleLeave} />
      )}
    </div>
  );
}

export default App;