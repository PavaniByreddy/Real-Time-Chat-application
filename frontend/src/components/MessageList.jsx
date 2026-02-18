import React, { useEffect, useRef } from 'react';

const MessageList = ({ messages, currentUsername, conversationType }) => {
  const messagesEndRef = useRef(null);

  // Auto-scroll to bottom when new messages arrive
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const formatTime = (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleTimeString('en-US', {
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  const isOwnMessage = (username) => {
    return username === currentUsername;
  };

  return (
    <div className="messages-container">
      {conversationType === 'dm' && (
        <div className="dm-indicator">
          🔒 Direct Message
        </div>
      )}
      {messages.length === 0 ? (
        <div className="empty-chat">
          <p>👋 No messages yet. Start the conversation!</p>
        </div>
      ) : (
        <>
          {messages.map((msg, index) => (
            <div
              key={msg._id || index}
              className={`message ${
                isOwnMessage(msg.username) ? 'own-message' : 'other-message'
              }`}
            >
              <div className="message-content">
                {!isOwnMessage(msg.username) && (
                  <div className="message-username">{msg.username}</div>
                )}
                <div className="message-text">{msg.content}</div>
                <div className="message-time">{formatTime(msg.timestamp)}</div>
              </div>
            </div>
          ))}
          <div ref={messagesEndRef} />
        </>
      )}
    </div>
  );
};

export default MessageList;