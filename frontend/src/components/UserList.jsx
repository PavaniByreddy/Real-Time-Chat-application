import React from 'react';

const UserList = ({ users, currentUsername, onStartDM }) => {
  return (
    <div className="user-list-container">
      <div className="user-list-header">
        <h3>Online Users</h3>
        <span className="online-count">{users.length}</span>
      </div>
      
      <div className="user-list">
        {users.length === 0 ? (
          <p className="no-users">No users online</p>
        ) : (
          users.map((user) => {
            const username = typeof user === 'string' ? user : user.username;
            const userId = typeof user === 'object' ? user.id : null;
            return (
              <div
                key={username}
                className={`user-item ${
                  username === currentUsername ? 'current-user' : ''
                }`}
              >
                <span className="user-status">🟢</span>
                <span className="user-name">
                  {username}
                  {username === currentUsername && ' (You)'}
                </span>
                {username !== currentUsername && onStartDM && (
                  <button
                    className="dm-button"
                    onClick={() => onStartDM({ username, id: userId })}
                    title="Send direct message"
                  >
                    💬
                  </button>
                )}
              </div>
            );
          })
        )}
      </div>
    </div>
  );
};

export default UserList;