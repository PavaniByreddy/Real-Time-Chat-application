# Frontend - Real-Time Chat Application

React.js frontend with Socket.IO client for real-time chat application.

## 🛠️ Tech Stack

- **React 18** - UI library
- **Socket.IO Client** - WebSocket client for real-time communication
- **CSS3** - Modern styling with gradients and animations
- **React Hooks** - useState, useEffect, useRef

## 📋 Prerequisites

- Node.js 14 or higher
- npm or yarn
- Backend server running (Python FastAPI)

## 🚀 Installation

### 1. Navigate to Frontend Directory

```bash
cd frontend
```

### 2. Install Dependencies

```bash
npm install
```

Or with yarn:

```bash
yarn install
```

### 3. Configure Environment Variables

```bash
# Copy the example env file
cp .env.example .env

# Edit .env if needed (default is localhost:8000)
nano .env
```

Example `.env`:
```
REACT_APP_SOCKET_URL=http://localhost:8000
```

## ▶️ Running the Application

### Development Mode

```bash
npm start
```

Or with yarn:

```bash
yarn start
```

The application will open in your browser at `http://localhost:3000`

## 🏗️ Build for Production

```bash
npm run build
```

This creates an optimized production build in the `build` folder.

## 📁 Project Structure

```
frontend/
├── public/
│   └── index.html          # HTML template
├── src/
│   ├── components/
│   │   ├── Chat.jsx        # Main chat container
│   │   ├── LoginForm.jsx   # Username entry
│   │   ├── MessageList.jsx # Display messages
│   │   ├── MessageInput.jsx# Send message input
│   │   ├── UserList.jsx    # Online users sidebar
│   │   └── TypingIndicator.jsx # Typing indicator
│   ├── services/
│   │   └── socket.js       # Socket.IO connection
│   ├── App.jsx             # Main app component
│   ├── App.css             # Styling
│   ├── index.js            # React entry point
│   └── index.css           # Global styles
├── package.json            # Dependencies
├── .env.example            # Environment variables template
└── README.md              # This file
```

## 🎨 Features

### User Interface
- ✅ Modern, gradient-based design
- ✅ Responsive layout (mobile & desktop)
- ✅ Smooth animations
- ✅ WhatsApp-style message bubbles
- ✅ Auto-scroll to latest messages
- ✅ Clean typography

### Functionality
- ✅ Real-time messaging
- ✅ Online users list
- ✅ Typing indicators
- ✅ Connection status
- ✅ Message timestamps
- ✅ System notifications
- ✅ Auto-reconnection

## 🔧 Configuration

### Change Backend URL

Edit `.env`:
```
REACT_APP_SOCKET_URL=http://your-backend-url:8000
```

### Change Port

By default, React runs on port 3000. To change:

```bash
PORT=3001 npm start
```

Or add to `.env`:
```
PORT=3001
```

## 📱 Components Overview

### LoginForm
- Username input with validation
- Join button
- Error messaging

### Chat
- Main container for chat functionality
- Manages Socket.IO connection
- Handles all events

### MessageList
- Displays all messages
- Auto-scrolls to bottom
- Differentiates own/other messages

### MessageInput
- Text input field
- Send button
- Typing detection

### UserList
- Shows online users
- Highlights current user
- Real-time updates

### TypingIndicator
- Shows who's typing
- Animated dots
- Auto-hides

## 🎭 Socket.IO Events

### Emitting (Client → Server)
```javascript
socket.emit('join', { username: 'John' });
socket.emit('send_message', { message: 'Hello!' });
socket.emit('typing', {});
socket.emit('stop_typing', {});
```

### Listening (Server → Client)
```javascript
socket.on('connected', (data) => { /* ... */ });
socket.on('chat_history', (data) => { /* ... */ });
socket.on('receive_message', (data) => { /* ... */ });
socket.on('user_joined', (data) => { /* ... */ });
socket.on('user_left', (data) => { /* ... */ });
socket.on('user_typing', (data) => { /* ... */ });
socket.on('user_stop_typing', (data) => { /* ... */ });
socket.on('error', (data) => { /* ... */ });
```

## 🐛 Troubleshooting

**Cannot connect to backend:**
- Check if backend server is running on port 8000
- Verify REACT_APP_SOCKET_URL in .env
- Check browser console for errors

**CORS errors:**
- Ensure backend has proper CORS configuration
- Check backend allows your frontend origin

**Port 3000 already in use:**
```bash
# Kill process on port 3000
lsof -ti:3000 | xargs kill

# Or use different port
PORT=3001 npm start
```

**Messages not appearing:**
- Check browser console for errors
- Verify Socket.IO connection status
- Check backend logs

**Styling issues:**
- Clear browser cache
- Hard refresh (Ctrl+Shift+R or Cmd+Shift+R)
- Check if CSS files are loaded

## 🚀 Deployment

### Deploy to Vercel

```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
vercel
```

### Deploy to Netlify

```bash
# Build the app
npm run build

# Deploy the build folder to Netlify
# Or connect GitHub repo for automatic deployment
```

### Deploy to GitHub Pages

```bash
# Install gh-pages
npm install --save-dev gh-pages

# Add to package.json scripts:
"predeploy": "npm run build",
"deploy": "gh-pages -d build"

# Deploy
npm run deploy
```

## 🔐 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| REACT_APP_SOCKET_URL | Backend server URL | http://localhost:8000 |
| PORT | Development server port | 3000 |

## 📊 Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## 🎨 Customization

### Change Color Theme

Edit `App.css` and modify gradient colors:

```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

Replace with your colors:
```css
background: linear-gradient(135deg, #your-color-1 0%, #your-color-2 100%);
```

### Change Font

Edit `App.css`:
```css
font-family: 'Your Font', sans-serif;
```

### Modify Layout

- Sidebar width: `.chat-sidebar { width: 250px; }`
- Message width: `.message { max-width: 70%; }`
- Container size: `.chat-container { max-width: 1200px; }`

## 📝 Notes

- This is a development build. For production, optimize and minify
- Add authentication for production use
- Implement message encryption for security
- Add rate limiting on inputs
- Test thoroughly before deployment

## 📄 License

MIT License - Free to use for learning and commercial purposes

## 🆘 Support

If you encounter issues:
1. Check backend is running
2. Verify .env configuration
3. Check browser console for errors
4. Review backend logs
5. Test Socket.IO connection

---

**Happy Coding! 💬🚀**