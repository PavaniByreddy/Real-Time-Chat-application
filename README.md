# 💬 Real-Time Chat Application

A modern, full-stack real-time chat application built with **React.js**, **Python FastAPI**, **Socket.IO**, and **MongoDB**.

![Tech Stack](https://img.shields.io/badge/React-18-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green)
![MongoDB](https://img.shields.io/badge/MongoDB-Latest-success)
![Socket.IO](https://img.shields.io/badge/Socket.IO-4.6-orange)

## ✨ Features

### 🔥 Core Features
- ✅ **Real-time messaging** - Messages delivered instantly via WebSockets
- ✅ **User presence** - See who's online in real-time
- ✅ **Typing indicators** - Know when someone is typing
- ✅ **Chat history** - Messages persist in MongoDB
- ✅ **Auto-reconnection** - Seamless reconnection on disconnect
- ✅ **Responsive design** - Works on desktop and mobile

### 🎨 UI/UX Features
- Modern gradient design
- Smooth animations
- WhatsApp-style message bubbles
- Auto-scroll to latest messages
- Connection status indicator
- System notifications

## 🏗️ Architecture

```
┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐
│   React.js      │◄───────►│  FastAPI +      │◄───────►│    MongoDB      │
│   Frontend      │ Socket.IO│  Python-SocketIO│  Motor  │   Database      │
│  (Port 3000)    │ WebSocket│   (Port 8000)   │         │  (Port 27017)   │
└─────────────────┘         └─────────────────┘         └─────────────────┘
```

## 🛠️ Tech Stack

### Frontend
- **React 18** - UI library with hooks
- **Socket.IO Client** - WebSocket client
- **CSS3** - Modern styling

### Backend
- **FastAPI** - Modern Python web framework
- **Python-SocketIO** - WebSocket server
- **Motor** - Async MongoDB driver
- **Uvicorn** - ASGI server

### Database
- **MongoDB** - NoSQL database for messages and users

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js** (v14 or higher) - [Download](https://nodejs.org/)
- **Python** (v3.8 or higher) - [Download](https://www.python.org/)
- **MongoDB** - Either:
  - Local: [Download](https://www.mongodb.com/try/download/community)
  - Cloud: [MongoDB Atlas](https://www.mongodb.com/cloud/atlas) (Recommended)

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd chat-app-fullstack
```

### 2. Setup Backend

```bash
# Navigate to backend
cd backend

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your MongoDB URL

# Run the server
python main.py
```

Backend will run on `http://localhost:8000`

### 3. Setup Frontend

```bash
# Open new terminal, navigate to frontend
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env
# Default backend URL is http://localhost:8000

# Run the app
npm start
```

Frontend will open at `http://localhost:3000`

### 4. Start Chatting! 🎉

1. Open `http://localhost:3000` in your browser
2. Enter a username (minimum 3 characters)
3. Click "Join Chat"
4. Open another browser tab/window to simulate multiple users
5. Start chatting in real-time!

## 📁 Project Structure

```
chat-app-fullstack/
│
├── backend/                    # Python Backend
│   ├── main.py                # FastAPI + Socket.IO server
│   ├── database.py            # MongoDB connection
│   ├── models.py              # Pydantic models
│   ├── requirements.txt       # Python dependencies
│   ├── .env.example           # Environment template
│   └── README.md             # Backend docs
│
├── frontend/                   # React Frontend
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── Chat.jsx      # Main chat container
│   │   │   ├── LoginForm.jsx # Username entry
│   │   │   ├── MessageList.jsx
│   │   │   ├── MessageInput.jsx
│   │   │   ├── UserList.jsx
│   │   │   └── TypingIndicator.jsx
│   │   ├── services/
│   │   │   └── socket.js     # Socket.IO client
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── index.js
│   ├── package.json
│   ├── .env.example
│   └── README.md             # Frontend docs
│
└── README.md                 # This file
```

## 🔌 WebSocket Events

### Client → Server
| Event | Data | Description |
|-------|------|-------------|
| `join` | `{ username }` | User joins chat |
| `send_message` | `{ message }` | Send message |
| `typing` | `{}` | User is typing |
| `stop_typing` | `{}` | User stopped typing |

### Server → Client
| Event | Data | Description |
|-------|------|-------------|
| `connected` | `{ sid }` | Connection confirmed |
| `chat_history` | `{ messages }` | Historical messages |
| `receive_message` | `{ message }` | New message |
| `user_joined` | `{ username, active_users }` | User joined |
| `user_left` | `{ username, active_users }` | User left |
| `user_typing` | `{ username }` | Someone typing |
| `user_stop_typing` | `{ username }` | Stopped typing |
| `error` | `{ message }` | Error occurred |

## 🗄️ Database Schema

### Users Collection
```javascript
{
  _id: ObjectId,
  username: String (unique),
  created_at: DateTime,
  last_seen: DateTime
}
```

### Messages Collection
```javascript
{
  _id: ObjectId,
  user_id: String,
  username: String,
  content: String,
  timestamp: DateTime
}
```

## 🧪 Testing

### Test Backend API

```bash
# Health check
curl http://localhost:8000/api/health

# Get messages
curl http://localhost:8000/api/messages

# API Documentation (Swagger)
open http://localhost:8000/docs
```

### Test Frontend

1. Open multiple browser tabs
2. Enter different usernames
3. Test messaging between tabs
4. Check typing indicators
5. Test disconnect/reconnect

## 🐛 Troubleshooting

### Backend Issues

**MongoDB Connection Error:**
```bash
# Check if MongoDB is running
sudo systemctl status mongod  # Linux
brew services list            # Mac

# Or use MongoDB Atlas (cloud)
```

**Port 8000 already in use:**
```bash
# Find and kill process
lsof -ti:8000 | xargs kill

# Or change port in .env
```

### Frontend Issues

**Cannot connect to backend:**
- Verify backend is running on port 8000
- Check REACT_APP_SOCKET_URL in .env
- Check browser console for errors

**Port 3000 already in use:**
```bash
# Kill process
lsof -ti:3000 | xargs kill

# Or use different port
PORT=3001 npm start
```

### CORS Issues

If you get CORS errors:
1. Check backend CORS configuration in `main.py`
2. Ensure frontend URL is allowed
3. Restart both servers

## 🚀 Deployment

### Backend Deployment

**Heroku:**
```bash
heroku create your-app-backend
heroku config:set MONGODB_URL=your_mongodb_url
git push heroku main
```

**Railway:**
1. Connect GitHub repository
2. Add environment variables
3. Deploy automatically

### Frontend Deployment

**Vercel:**
```bash
npm install -g vercel
vercel
```

**Netlify:**
1. Build: `npm run build`
2. Deploy `build` folder
3. Or connect GitHub for auto-deploy

### MongoDB Atlas (Cloud Database)

1. Create free account at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create cluster
3. Get connection string
4. Update backend `.env`:
```
MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/chatapp
```

## 🎓 Learning Resources

### Concepts Covered
- WebSocket communication
- Real-time bidirectional data flow
- Async programming in Python
- React hooks (useState, useEffect, useRef)
- MongoDB with async operations
- Event-driven architecture
- CORS handling
- Environment variables

### Related Technologies
- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **Socket.IO Docs**: https://socket.io/
- **React Docs**: https://react.dev/
- **MongoDB Docs**: https://docs.mongodb.com/

## 🔐 Security Considerations

For production deployment:

- ✅ Add user authentication (JWT, OAuth)
- ✅ Implement rate limiting
- ✅ Sanitize user inputs
- ✅ Use HTTPS/WSS
- ✅ Add message encryption
- ✅ Implement proper CORS
- ✅ Add input validation
- ✅ Use environment variables for secrets
- ✅ Add logging and monitoring
- ✅ Implement user permissions

## 🎨 Customization Ideas

Want to extend the app? Try adding:

- 🔐 User authentication
- 🖼️ Image/file sharing
- 📱 Push notifications
- 🎨 Message formatting (bold, italic)
- 😀 Emoji picker
- 🗂️ Multiple chat rooms
- 📹 Video/audio calls (WebRTC)
- 🔍 Message search
- ✏️ Edit/delete messages
- 👍 Message reactions
- 🌙 Dark mode
- 📊 User analytics

## 📊 Performance Tips

- Use message pagination for large chat history
- Implement lazy loading for messages
- Add database indexes for faster queries
- Use connection pooling
- Implement caching (Redis)
- Optimize bundle size
- Use CDN for static assets

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT License - Free to use for learning and commercial purposes.

## 🆘 Support

If you encounter any issues:

1. Check the troubleshooting section
2. Review backend and frontend READMEs
3. Check server logs for errors
4. Verify environment configuration
5. Test Socket.IO connection

## 📞 Contact

For questions or support, please open an issue on GitHub.

---

## 🎉 Congratulations!

You now have a fully functional real-time chat application! 

**Built with ❤️ using React, FastAPI, Socket.IO, and MongoDB**

---

### Quick Command Reference

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py

# Frontend
cd frontend
npm install
npm start

# Access
Frontend: http://localhost:3000
Backend: http://localhost:8000
API Docs: http://localhost:8000/docs
```

**Happy Coding! 🚀💬**