import React from 'react';

const ConversationList = ({
  currentConversationId,
  onSelectConversation,
  dmConversations
}) => {
  return (
    <div className="conversation-list-container">
      <div className="conversation-list-header">
        <h3>Conversations</h3>
      </div>

      <div className="conversation-list">
        {/* Group Chat */}
        <div
          className={`conversation-item ${
            currentConversationId === 'group' ? 'active' : ''
          }`}
          onClick={() => onSelectConversation('group', 'Group Chat')}
        >
          <span className="conversation-icon">💬</span>
          <div className="conversation-info">
            <span className="conversation-name">Group Chat</span>
          </div>
        </div>

        {/* Direct Messages */}
        {dmConversations && dmConversations.length > 0 && (
          <>
            <div className="conversation-divider">Direct Messages</div>
            {dmConversations.map((dm) => (
              <div
                key={dm.id}
                className={`conversation-item dm ${
                  currentConversationId === dm.id ? 'active' : ''
                }`}
                onClick={() => onSelectConversation(dm.id, dm.name, dm.recipientId)}
              >
                <span className="conversation-icon">👤</span>
                <div className="conversation-info">
                  <span className="conversation-name">{dm.name}</span>
                </div>
              </div>
            ))}
          </>
        )}

        {/* Empty state */}
        {(!dmConversations || dmConversations.length === 0) && (
          <div className="no-conversations">
            <p>No direct messages yet</p>
            <p className="hint">Click a user to start messaging</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default ConversationList;
