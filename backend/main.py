from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import socketio
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import uvicorn
from bson import ObjectId

# Import database and models
from database import get_database
from models import (
    UserSignup, UserSignin, User, UserResponse, 
    Token, Message, MessageCreate, UserJoin
)
from auth import (
    hash_password, verify_password, 
    create_access_token, verify_token, 
    ACCESS_TOKEN_EXPIRE_MINUTES
)

# Initialize FastAPI
app = FastAPI(
    title="Real-Time Chat API with Authentication",
    description="WebSocket-based chat application with JWT authentication and MongoDB",
    version="2.0.0"
)

# Security
security = HTTPBearer()

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Socket.IO with async mode
sio = socketio.AsyncServer(
    async_mode='asgi',
    cors_allowed_origins='*',
    logger=True,
    engineio_logger=False
)

# Wrap FastAPI with Socket.IO ASGI app
socket_app = socketio.ASGIApp(
    socketio_server=sio,
    other_asgi_app=app
)

# Get database instance
db = get_database()

# Active users tracking (in-memory)
active_users: Dict[str, Dict] = {}

# ==================== AUTHENTICATION HELPERS ====================

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """Verify JWT token and return user info"""
    token = credentials.credentials
    username = verify_token(token)
    
    if not username:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    
    user = await db.users.find_one({"username": username})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user

# ==================== AUTHENTICATION ROUTES ====================

@app.post("/api/auth/signup", response_model=Token)
async def signup(user_data: UserSignup):
    """Register a new user"""
    try:
        # Check if username already exists
        existing_user = await db.users.find_one({"username": user_data.username})
        if existing_user:
            raise HTTPException(status_code=400, detail="Username already taken")
        
        # Check if email already exists
        existing_email = await db.users.find_one({"email": user_data.email})
        if existing_email:
            raise HTTPException(status_code=400, detail="Email already registered")
        
        # Hash password
        hashed_password = hash_password(user_data.password)
        
        # Create user document
        user_doc = {
            "username": user_data.username,
            "email": user_data.email,
            "password_hash": hashed_password,
            "created_at": datetime.utcnow(),
            "last_seen": datetime.utcnow()
        }
        
        # Insert into database
        result = await db.users.insert_one(user_doc)
        
        # Create access token
        access_token = create_access_token(
            data={"sub": user_data.username},
            expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        )
        
        return Token(
            access_token=access_token,
            token_type="bearer",
            username=user_data.username,
            email=user_data.email
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Signup failed: {str(e)}")

@app.post("/api/auth/signin", response_model=Token)
async def signin(user_data: UserSignin):
    """Login user"""
    try:
        # Find user
        user = await db.users.find_one({"username": user_data.username})
        
        if not user:
            raise HTTPException(status_code=401, detail="Invalid username or password")
        
        # Verify password
        if not verify_password(user_data.password, user["password_hash"]):
            raise HTTPException(status_code=401, detail="Invalid username or password")
        
        # Update last seen
        await db.users.update_one(
            {"username": user_data.username},
            {"$set": {"last_seen": datetime.utcnow()}}
        )
        
        # Create access token
        access_token = create_access_token(
            data={"sub": user_data.username},
            expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        )
        
        return Token(
            access_token=access_token,
            token_type="bearer",
            username=user["username"],
            email=user["email"]
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Signin failed: {str(e)}")

@app.get("/api/auth/verify")
async def verify_auth(current_user: dict = Depends(get_current_user)):
    """Verify if token is valid"""
    return {
        "valid": True,
        "username": current_user["username"],
        "email": current_user["email"]
    }

@app.get("/api/auth/me", response_model=UserResponse)
async def get_current_user_info(current_user: dict = Depends(get_current_user)):
    """Get current user information"""
    return UserResponse(
        username=current_user["username"],
        email=current_user["email"],
        created_at=current_user["created_at"]
    )

# ==================== REST API ROUTES ====================

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Real-Time Chat API",
        "status": "running",
        "websocket": "Socket.IO enabled"
    }

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "ok",
        "database": "connected",
        "active_users": len(active_users)
    }

@app.get("/api/messages")
async def get_messages(limit: int = 50):
    """Get recent messages from group chat"""
    try:
        messages = await db.messages.find({"conversation_id": "group"}).sort("timestamp", -1).limit(limit).to_list(limit)
        # Reverse to get oldest first
        messages.reverse()
        # Convert ObjectId to string
        for msg in messages:
            msg["_id"] = str(msg["_id"])
            msg["timestamp"] = msg["timestamp"].isoformat()
        return {"success": True, "messages": messages, "count": len(messages)}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.get("/api/messages/{conversation_id}")
async def get_conversation_messages(
    conversation_id: str,
    limit: int = 50,
    current_user: dict = Depends(get_current_user)
):
    """Get messages for a specific conversation"""
    try:
        user_id = str(current_user["_id"])

        # Verify user has access to this conversation
        if conversation_id != "group" and user_id not in conversation_id:
            raise HTTPException(status_code=403, detail="Access denied")

        messages = await db.messages.find(
            {"conversation_id": conversation_id}
        ).sort("timestamp", -1).limit(limit).to_list(limit)

        messages.reverse()

        # Convert ObjectId to string and ensure datetime is serializable
        for msg in messages:
            msg["_id"] = str(msg["_id"])
            if isinstance(msg.get("timestamp"), datetime):
                msg["timestamp"] = msg["timestamp"].isoformat()

        return {"success": True, "messages": messages, "count": len(messages)}
    except HTTPException:
        raise
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.get("/api/users")
async def get_users():
    """Get all registered users"""
    try:
        users = await db.users.find().to_list(100)
        for user in users:
            user["_id"] = str(user["_id"])
        return {"success": True, "users": users, "count": len(users)}
    except Exception as e:
        return {"success": False, "error": str(e)}

# ==================== SOCKET.IO EVENT HANDLERS ====================

@sio.event
async def connect(sid, environ):
    """Handle client connection"""
    print(f"🔌 Client connected: {sid}")
    await sio.emit('connected', {'sid': sid, 'message': 'Connected successfully'}, room=sid)

@sio.event
async def disconnect(sid):
    """Handle client disconnection"""
    print(f"🔌 Client disconnected: {sid}")
    
    # Remove user from active users
    if sid in active_users:
        user_info = active_users[sid]
        username = user_info['username']
        
        # Update last seen in database
        await db.users.update_one(
            {"username": username},
            {"$set": {"last_seen": datetime.utcnow()}}
        )
        
        # Remove from active users
        del active_users[sid]
        
        # Get updated active users list
        active_usernames = list(set([u['username'] for u in active_users.values()]))
        
        # Notify all clients that user left
        await sio.emit('user_left', {
            'username': username,
            'active_users': active_usernames,
            'online_count': len(active_usernames)
        })
        
        print(f"👋 {username} left the chat")

@sio.event
async def join(sid, data):
    """Handle user joining the chat with JWT token"""
    try:
        token = data.get('token', '').strip()
        
        if not token:
            await sio.emit('error', {'message': 'Authentication token required'}, room=sid)
            return
        
        # Verify token
        username = verify_token(token)
        if not username:
            await sio.emit('error', {'message': 'Invalid or expired token'}, room=sid)
            return
        
        # Find user in database
        user = await db.users.find_one({"username": username})
        if not user:
            await sio.emit('error', {'message': 'User not found'}, room=sid)
            return
        
        user_id = str(user["_id"])

        # Update last seen
        await db.users.update_one(
            {"username": username},
            {"$set": {"last_seen": datetime.utcnow()}}
        )

        # Store user in active users
        active_users[sid] = {
            'user_id': user_id,
            'username': username,
            'email': user.get('email', ''),
            'sid': sid
        }

        # Socket.IO room management for DM support
        await sio.enter_room(sid, "group")  # Join group chat room
        await sio.enter_room(sid, f"user_{user_id}")  # Join user-specific room for DMs
        
        # Send chat history to the new user
        messages = await db.messages.find().sort("timestamp", -1).limit(50).to_list(50)
        messages.reverse()

        # Convert ObjectId and datetime to string
        for msg in messages:
            msg["_id"] = str(msg["_id"])
            if "timestamp" in msg:
                msg["timestamp"] = msg["timestamp"].isoformat()

        await sio.emit('chat_history', {'messages': messages}, room=sid)
        
        # Get active usernames
        active_usernames = list(set([u['username'] for u in active_users.values()]))
        
        # Notify all clients about new user
        await sio.emit('user_joined', {
            'username': username,
            'active_users': active_usernames,
            'online_count': len(active_usernames)
        })
        
        print(f"👤 {username} joined the chat (Total online: {len(active_usernames)})")
        
    except Exception as e:
        print(f"❌ Error in join: {e}")
        await sio.emit('error', {'message': 'Failed to join chat'}, room=sid)

def generate_conversation_id(user_id1: str, user_id2: str) -> str:
    """Generate deterministic conversation ID for DM"""
    sorted_ids = sorted([user_id1, user_id2])
    return f"dm_{sorted_ids[0]}_{sorted_ids[1]}"

@sio.event
async def send_message(sid, data):
    """Handle sending a message (group or DM)"""
    try:
        # Check if user is in active users
        if sid not in active_users:
            await sio.emit('error', {'message': 'User not authenticated'}, room=sid)
            return

        user_info = active_users[sid]
        message_content = data.get('message', '').strip()
        recipient_id = data.get('recipient_id')  # None = group chat, user_id = DM

        if not message_content:
            return

        # Determine conversation context
        if recipient_id:
            # Direct message
            recipient_user = await db.users.find_one({"_id": ObjectId(recipient_id)})
            if not recipient_user:
                await sio.emit('error', {'message': 'Recipient not found'}, room=sid)
                return

            conversation_id = generate_conversation_id(user_info['user_id'], recipient_id)
            recipient_username = recipient_user['username']
        else:
            # Group chat
            conversation_id = "group"
            recipient_username = None

        # Create message document
        message_doc = {
            "user_id": user_info['user_id'],
            "username": user_info['username'],
            "content": message_content,
            "timestamp": datetime.utcnow(),
            "recipient_id": recipient_id,
            "recipient_username": recipient_username,
            "conversation_id": conversation_id
        }

        # Save to database
        result = await db.messages.insert_one(message_doc)
        message_doc["_id"] = str(result.inserted_id)

        # Prepare response
        message_response = {
            '_id': message_doc["_id"],
            'user_id': message_doc['user_id'],
            'username': message_doc['username'],
            'content': message_doc['content'],
            'timestamp': message_doc['timestamp'].isoformat(),
            'recipient_id': recipient_id,
            'recipient_username': recipient_username,
            'conversation_id': conversation_id
        }

        # Route message
        if recipient_id:
            # DM: Send to both sender and recipient via user-specific rooms
            await sio.emit('receive_message', message_response, room=f"user_{user_info['user_id']}")
            await sio.emit('receive_message', message_response, room=f"user_{recipient_id}")
            print(f"💬 {user_info['username']} → {recipient_username}: {message_content}")
        else:
            # Group chat: Broadcast to everyone in group room
            await sio.emit('receive_message', message_response, room="group")
            print(f"💬 {user_info['username']}: {message_content}")

    except Exception as e:
        print(f"❌ Error sending message: {e}")
        await sio.emit('error', {'message': 'Failed to send message'}, room=sid)

@sio.event
async def typing(sid, data):
    """Handle typing indicator"""
    try:
        if sid in active_users:
            username = active_users[sid]['username']
            # Broadcast to all except sender
            await sio.emit('user_typing', {'username': username}, skip_sid=sid)
    except Exception as e:
        print(f"❌ Error in typing: {e}")

@sio.event
async def stop_typing(sid, data):
    """Handle stop typing indicator"""
    try:
        if sid in active_users:
            username = active_users[sid]['username']
            # Broadcast to all except sender
            await sio.emit('user_stop_typing', {'username': username}, skip_sid=sid)
    except Exception as e:
        print(f"❌ Error in stop_typing: {e}")

# ==================== MAIN ====================

if __name__ == "__main__":
    print("🚀 Starting Real-Time Chat Server...")
    print("📡 WebSocket server running on http://localhost:8000")
    print("📄 API docs available at http://localhost:8000/docs")
    
    uvicorn.run(
        socket_app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )