import React, { useState } from 'react';

const MessageInput = ({ onSendMessage, onTyping, onStopTyping, currentConversation }) => {
  const [message, setMessage] = useState('');
  const [typingTimeout, setTypingTimeout] = useState(null);

  const handleChange = (e) => {
    const value = e.target.value;
    setMessage(value);

    // Emit typing event
    if (onTyping) {
      onTyping();
    }

    // Clear existing timeout
    if (typingTimeout) {
      clearTimeout(typingTimeout);
    }

    // Set new timeout to stop typing indicator
    const timeout = setTimeout(() => {
      if (onStopTyping) {
        onStopTyping();
      }
    }, 1000);

    setTypingTimeout(timeout);
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    const trimmedMessage = message.trim();

    if (trimmedMessage === '') {
      return;
    }

    // Send message
    onSendMessage(trimmedMessage);

    // Clear input
    setMessage('');

    // Stop typing indicator
    if (onStopTyping) {
      onStopTyping();
    }

    // Clear timeout
    if (typingTimeout) {
      clearTimeout(typingTimeout);
    }
  };

  const placeholder = currentConversation
    ? currentConversation.type === 'group'
      ? 'Type your message...'
      : `Message ${currentConversation.name}...`
    : 'Type your message...';

  return (
    <form onSubmit={handleSubmit} className="message-input-container">
      <input
        type="text"
        placeholder={placeholder}
        value={message}
        onChange={handleChange}
        className="message-input"
        maxLength={1000}
        autoFocus
      />
      <button
        type="submit"
        className="send-button"
        disabled={message.trim() === ''}
      >
        Send
      </button>
    </form>
  );
};

export default MessageInput;