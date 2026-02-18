import React, { useState, useEffect, useCallback } from 'react';
import socket from '../services/socket';
import MessageList from './MessageList';
import MessageInput from './MessageInput';
import UserList from './UserList';
import TypingIndicator from './TypingIndicator';
import ConversationList from './ConversationList';

const Chat = ({ username, onLeave }) => {
  const [messages, setMessages] = useState([]);
  const [activeUsers, setActiveUsers] = useState([]);
  const [typingUsers, setTypingUsers] = useState([]);
  const [connected, setConnected] = useState(false);
  const [currentConversation, setCurrentConversation] = useState({
    id: 'group',
    type: 'group',
    name: 'Group Chat',
    recipientId: null
  });
  const [dmConversations, setDmConversations] = useState([]);

  const addSystemMessage = useCallback((content) => {
    const systemMsg = {
      _id: Date.now(),
      username: 'System',
      content: content,
      timestamp: new Date().toISOString(),
      isSystem: true,
    };
    setMessages((prev) => [...prev, systemMsg]);
  }, []);

  const setupSocketListeners = useCallback(() => {
    // Connection confirmed
    socket.on('connected', (data) => {
      console.log('Connected:', data);
      setConnected(true);
    });

    // Receive chat history
    socket.on('chat_history', (data) => {
      console.log('Chat history received:', data.messages.length);
      setMessages(data.messages);
    });

    // Receive new message - Filter by current conversation
    socket.on('receive_message', (data) => {
      console.log('New message:', data);
      setMessages((prevMessages) => {
        // Check if message belongs to current conversation
        if (data.conversation_id === currentConversation.id) {
          return [...prevMessages, data];
        }
        return prevMessages;
      });
    });

    // User joined
    socket.on('user_joined', (data) => {
      console.log('User joined:', data.username);
      setActiveUsers(data.active_users);
      
      // Show notification (optional)
      if (data.username !== username) {
        addSystemMessage(`${data.username} joined the chat`);
      }
    });

    // User left
    socket.on('user_left', (data) => {
      console.log('User left:', data.username);
      setActiveUsers(data.active_users);
      addSystemMessage(`${data.username} left the chat`);
    });

    // User typing
    socket.on('user_typing', (data) => {
      setTypingUsers((prev) => {
        if (!prev.includes(data.username)) {
          return [...prev, data.username];
        }
        return prev;
      });
    });

    // User stop typing
    socket.on('user_stop_typing', (data) => {
      setTypingUsers((prev) => prev.filter((user) => user !== data.username));
    });

    // Error
    socket.on('error', (data) => {
      console.error('Socket error:', data.message);
      alert(`Error: ${data.message}`);
    });

    // Connection events
    socket.on('connect', () => {
      setConnected(true);
    });

    socket.on('disconnect', () => {
      setConnected(false);
    });
  }, [username, addSystemMessage, currentConversation]);

  useEffect(() => {
    // Connect to socket
    socket.connect();

    // Setup event listeners
    setupSocketListeners();

    // Join chat room with JWT token
    const token = localStorage.getItem('token');
    if (token) {
      socket.emit('join', { token });
      // Store userId for DM conversation ID generation
      // Try to decode from token or fetch from API
      try {
        const base64Url = token.split('.')[1];
        const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
        const jsonPayload = decodeURIComponent(
          atob(base64)
            .split('')
            .map((c) => '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2))
            .join('')
        );
        const decoded = JSON.parse(jsonPayload);
        if (decoded.sub) {
          localStorage.setItem('userId', decoded.sub);
        }
      } catch (error) {
        console.error('Error decoding token:', error);
      }
    } else {
      console.error('No authentication token found');
      onLeave();
    }

    // Cleanup on unmount
    return () => {
      socket.off('connected');
      socket.off('chat_history');
      socket.off('receive_message');
      socket.off('user_joined');
      socket.off('user_left');
      socket.off('user_typing');
      socket.off('user_stop_typing');
      socket.off('error');
      socket.off('connect');
      socket.off('disconnect');
      socket.disconnect();
    };
  }, [setupSocketListeners, onLeave]);

  const handleSelectConversation = async (conversationId, conversationName, recipientId = null) => {
    setCurrentConversation({
      id: conversationId,
      type: conversationId === 'group' ? 'group' : 'dm',
      name: conversationName,
      recipientId: recipientId
    });

    // Fetch messages for this conversation
    try {
      const token = localStorage.getItem('token');
      const response = await fetch(`/api/messages/${conversationId}`, {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      const data = await response.json();
      if (data.success) {
        setMessages(data.messages);
      }
    } catch (error) {
      console.error('Error fetching conversation messages:', error);
    }
  };

  const handleStartDM = (user) => {
    const currentUserId = localStorage.getItem('userId');
    if (!currentUserId) {
      console.error('Current user ID not found');
      return;
    }
    const conversationId = generateConversationId(currentUserId, user.id);
    handleSelectConversation(conversationId, user.username, user.id);

    // Add to DM list if not already there
    setDmConversations((prev) => {
      const exists = prev.some((dm) => dm.id === conversationId);
      if (!exists) {
        return [...prev, { id: conversationId, name: user.username, recipientId: user.id }];
      }
      return prev;
    });
  };

  const generateConversationId = (userId1, userId2) => {
    const sorted = [userId1, userId2].sort();
    return `dm_${sorted[0]}_${sorted[1]}`;
  };

  const handleSendMessage = (message) => {
    socket.emit('send_message', {
      message,
      recipient_id: currentConversation.recipientId || null
    });
  };

  const handleTyping = () => {
    socket.emit('typing', {});
  };

  const handleStopTyping = () => {
    socket.emit('stop_typing', {});
  };

  const handleLeave = () => {
    socket.disconnect();
    // Clear stored auth data
    localStorage.removeItem('token');
    localStorage.removeItem('username');
    localStorage.removeItem('email');
    onLeave();
  };

  return (
    <div className="chat-screen">
      <div className="chat-container">
        {/* Header */}
        <div className="chat-header">
          <div className="header-left">
            <h2>💬 {currentConversation.name}</h2>
            <span className={`connection-status ${connected ? 'connected' : 'disconnected'}`}>
              {connected ? '● Online' : '● Offline'}
            </span>
          </div>
          <button onClick={handleLeave} className="leave-button">
            Leave
          </button>
        </div>

        {/* Main Chat Area - 3 Column Layout */}
        <div className="chat-main">
          {/* Left Sidebar: Conversations */}
          <aside className="conversation-sidebar">
            <ConversationList
              currentConversationId={currentConversation.id}
              onSelectConversation={handleSelectConversation}
              dmConversations={dmConversations}
            />
          </aside>

          {/* Center: Messages */}
          <div className="chat-messages">
            <MessageList
              messages={messages}
              currentUsername={username}
              conversationType={currentConversation.type}
            />
            <TypingIndicator typingUsers={typingUsers} />
            <MessageInput
              onSendMessage={handleSendMessage}
              onTyping={handleTyping}
              onStopTyping={handleStopTyping}
              currentConversation={currentConversation}
            />
          </div>

          {/* Right Sidebar: Online Users (only show for group chat) */}
          {currentConversation.type === 'group' && (
            <aside className="user-sidebar">
              <UserList
                users={activeUsers}
                currentUsername={username}
                onStartDM={handleStartDM}
              />
            </aside>
          )}
        </div>
      </div>
    </div>
  );
};

export default Chat;