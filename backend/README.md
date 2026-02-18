# Backend - Real-Time Chat API

Python FastAPI backend with Socket.IO and MongoDB for real-time chat application.

## 🛠️ Tech Stack

- **FastAPI** - Modern Python web framework
- **Python-SocketIO** - WebSocket support for real-time communication
- **Motor** - Async MongoDB driver
- **MongoDB** - NoSQL database
- **Uvicorn** - ASGI server

## 📋 Prerequisites

- Python 3.8 or higher
- MongoDB (local or Atlas)
- pip (Python package manager)

## 🚀 Installation

### 1. Create Virtual Environment (Recommended)

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup MongoDB

**Option A: Local MongoDB**
- Install MongoDB from https://www.mongodb.com/try/download/community
- Start MongoDB service
- MongoDB will run on `mongodb://localhost:27017`

**Option B: MongoDB Atlas (Cloud - Recommended)**
1. Create free account at https://www.mongodb.com/cloud/atlas
2. Create a new cluster
3. Get your connection string
4. Update `.env` file with your connection string

### 4. Configure Environment Variables

```bash
# Copy the example env file
cp .env.example .env

# Edit .env and update if needed
nano .env  # or use any text editor
```

Example `.env`:
```
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=chatapp
HOST=0.0.0.0
PORT=8000
```

## ▶️ Running the Server

### Development Mode

```bash
python main.py
```

Or with uvicorn directly:

```bash
uvicorn main:socket_app --reload --host 0.0.0.0 --port 8000
```

The server will start on `http://localhost:8000`

## 📡 API Endpoints

### REST API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Root endpoint (health check) |
| GET | `/api/health` | Server health status |
| GET | `/api/messages` | Get recent messages |
| GET | `/api/users` | Get all users |
| GET | `/docs` | Interactive API documentation (Swagger) |

### Socket.IO Events

**Client → Server:**
- `connect` - Initial connection
- `join` - User joins with username
- `send_message` - Send new message
- `typing` - User is typing
- `stop_typing` - User stopped typing
- `disconnect` - User leaves

**Server → Client:**
- `connected` - Connection confirmed
- `chat_history` - Historical messages
- `user_joined` - New user notification
- `user_left` - User left notification
- `receive_message` - New message broadcast
- `user_typing` - Someone is typing
- `user_stop_typing` - Typing stopped
- `error` - Error message

## 🗄️ Database Schema

### Users Collection
```json
{
  "_id": "ObjectId",
  "username": "string (unique)",
  "created_at": "datetime",
  "last_seen": "datetime"
}
```

### Messages Collection
```json
{
  "_id": "ObjectId",
  "user_id": "string",
  "username": "string",
  "content": "string",
  "timestamp": "datetime"
}
```

## 🧪 Testing

### Test REST API

```bash
# Health check
curl http://localhost:8000/api/health

# Get messages
curl http://localhost:8000/api/messages

# Get users
curl http://localhost:8000/api/users
```

### Test WebSocket Connection

Use the frontend application or Socket.IO client library.

## 📁 Project Structure

```
backend/
├── main.py              # Main FastAPI + Socket.IO server
├── database.py          # MongoDB connection
├── models.py            # Pydantic models
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
└── README.md           # This file
```

## 🔧 Configuration

### Change Port

Edit `.env`:
```
PORT=8080
```

### Change Database

Edit `.env`:
```
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=mychat
```

### CORS Settings

In `main.py`, modify:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Your frontend URL
    ...
)
```

## 🐛 Troubleshooting

**MongoDB Connection Error:**
```
Check if MongoDB is running:
sudo systemctl status mongod  # Linux
brew services list            # Mac
```

**Port Already in Use:**
```
Change PORT in .env file
or
Kill process: lsof -ti:8000 | xargs kill
```

**Module Not Found:**
```
Make sure virtual environment is activated
pip install -r requirements.txt
```

**Socket.IO Not Connecting:**
- Check CORS settings in main.py
- Verify frontend is connecting to correct URL
- Check firewall settings

## 📊 Monitoring

View logs in terminal:
```bash
python main.py
```

Access API documentation:
```
http://localhost:8000/docs
```

## 🚀 Deployment

### Deploy to Heroku

```bash
# Install Heroku CLI
heroku login
heroku create your-app-name

# Set environment variables
heroku config:set MONGODB_URL=your_mongodb_url

# Deploy
git push heroku main
```

### Deploy to Railway

1. Connect GitHub repository
2. Add environment variables
3. Deploy automatically

## 📝 Notes

- This is a development server. For production, use proper ASGI server configuration
- Add authentication for production use
- Implement rate limiting for API endpoints
- Add input sanitization
- Use environment variables for sensitive data

## 📄 License

MIT License - Free to use for learning and commercial purposes

## 🆘 Support

If you encounter issues:
1. Check MongoDB is running
2. Verify all dependencies are installed
3. Check .env configuration
4. Review server logs for errors

---

**Happy Coding! 🚀**