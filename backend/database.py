from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# MongoDB Configuration
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "chatapp")

# For authenticated MongoDB, use this format:
# MONGODB_URL=mongodb://username:password@localhost:27017/chatapp?authSource=admin

# Global database instance
_db_client = None
_database = None

def get_database():
    """
    Get MongoDB database instance (Singleton pattern)
    Returns the same database connection for all requests
    """
    global _db_client, _database
    
    if _database is None:
        print(f"🔗 Connecting to MongoDB at {MONGODB_URL}")
        try:
            _db_client = AsyncIOMotorClient(
                MONGODB_URL,
                serverSelectionTimeoutMS=5000,  # 5 second timeout
                connectTimeoutMS=5000
            )
            _database = _db_client[DATABASE_NAME]
            print(f"✅ Connected to database: {DATABASE_NAME}")
        except Exception as e:
            print(f"❌ MongoDB connection error: {e}")
            print("💡 Tips:")
            print("   1. Check if MongoDB is running")
            print("   2. If MongoDB requires auth, update MONGODB_URL in .env:")
            print("      MONGODB_URL=mongodb://username:password@localhost:27017/chatapp?authSource=admin")
            print("   3. Or use MongoDB Atlas (cloud) - no local setup needed!")
            raise
    
    return _database

async def close_database():
    """Close database connection"""
    global _db_client
    if _db_client:
        _db_client.close()
        print("🔒 Database connection closed")

# Create indexes for better performance
async def create_indexes():
    """Create database indexes"""
    db = get_database()
    
    try:
        # User indexes
        await db.users.create_index("username", unique=True)
        await db.users.create_index("created_at")
        
        # Message indexes
        await db.messages.create_index("timestamp")
        await db.messages.create_index("user_id")
        await db.messages.create_index("conversation_id")
        await db.messages.create_index("recipient_id")
        
        print("📊 Database indexes created")
    except Exception as e:
        print(f"⚠️  Index creation note: {e}")

if __name__ == "__main__":
    # Test connection
    import asyncio
    
    async def test_connection():
        try:
            db = get_database()
            # Test ping
            result = await db.command("ping")
            print("✅ MongoDB connection successful!")
            print(f"   Ping result: {result}")
            await create_indexes()
        except Exception as e:
            print(f"❌ MongoDB connection test failed: {e}")
        finally:
            await close_database()
    
    asyncio.run(test_connection())