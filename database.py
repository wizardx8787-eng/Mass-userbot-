import sqlite3
from datetime import datetime
from typing import List, Optional

class UserBotDB:
    def __init__(self, db_path='userbot.db'):
        self.db_path = db_path
        self.init_db()
    
    def init_db(self):
        """Initialize database tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                phone_number TEXT,
                has_2fa BOOLEAN DEFAULT 0,
                logged_in BOOLEAN DEFAULT 0,
                joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Sessions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                session_string TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')
        
        # Chat logs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chat_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                chat_id INTEGER,
                user_id INTEGER,
                action TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_user(self, user_id: int, username: str = None, 
                 first_name: str = None, phone: str = None):
        """Add or update user"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO users 
            (user_id, username, first_name, phone_number)
            VALUES (?, ?, ?, ?)
        ''', (user_id, username, first_name, phone))
        
        conn.commit()
        conn.close()
    
    def set_2fa_status(self, user_id: int, has_2fa: bool):
        """Update 2FA status"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE users 
            SET has_2fa = ? 
            WHERE user_id = ?
        ''', (has_2fa, user_id))
        
        conn.commit()
        conn.close()
    
    def save_session(self, user_id: int, session_string: str):
        """Save user session"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO sessions (user_id, session_string)
            VALUES (?, ?)
        ''', (user_id, session_string))
        
        conn.commit()
        conn.close()
    
    def get_user_sessions(self, user_id: int) -> List[str]:
        """Get all sessions for a user"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT session_string FROM sessions 
            WHERE user_id = ? 
            ORDER BY created_at DESC
        ''', (user_id,))
        
        sessions = [row[0] for row in cursor.fetchall()]
        conn.close()
        
        return sessions
    
    def log_action(self, chat_id: int, user_id: int, action: str):
        """Log user action"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO chat_logs (chat_id, user_id, action)
            VALUES (?, ?, ?)
        ''', (chat_id, user_id, action))
        
        conn.commit()
        conn.close()


# Global database instance
db = UserBotDB()
