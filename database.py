import MySQLdb
from MySQLdb.cursors import DictCursor

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'passwd': '',  # Add your MySQL password here
    'db': 'healthcare_bot',
}

def get_db_connection():
    """Create and return a database connection"""
    try:
        connection = MySQLdb.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            passwd=DB_CONFIG['passwd'],
            db=DB_CONFIG['db'],
            cursorclass=DictCursor
        )
        return connection
    except MySQLdb.Error as e:
        print(f"Database connection error: {e}")
        return None

def execute_query(query, params=None, fetch=True):
    """Execute a database query and return results"""
    connection = get_db_connection()
    if not connection:
        return None
    
    try:
        cursor = connection.cursor()
        cursor.execute(query, params or ())
        
        if fetch:
            results = cursor.fetchall()
            return results
        else:
            connection.commit()
            return cursor.lastrowid
    except MySQLdb.Error as e:
        print(f"Query execution error: {e}")
        return None
    finally:
        cursor.close()
        connection.close()

def get_all_symptoms():
    """Fetch all symptoms from database"""
    query = "SELECT * FROM symptoms ORDER BY symptom_name"
    return execute_query(query) or []

def get_all_health_tips():
    """Fetch all health tips from database"""
    query = "SELECT * FROM health_tips ORDER BY category, title"
    return execute_query(query) or []

def save_contact_message(name, email, subject, message):
    """Save a contact form submission"""
    query = """INSERT INTO contact_messages (name, email, subject, message) 
               VALUES (%s, %s, %s, %s)"""
    return execute_query(query, (name, email, subject, message), fetch=False)

def save_chat_history(user_id, user_message, bot_response):
    """Save chat conversation to database"""
    query = """INSERT INTO chat_history (user_id, user_message, bot_response) 
               VALUES (%s, %s, %s)"""
    return execute_query(query, (user_id, user_message, bot_response), fetch=False)

def get_user_by_email(email):
    """Get user by email address"""
    query = "SELECT * FROM users WHERE email = %s"
    results = execute_query(query, (email,))
    return results[0] if results else None

def create_user(username, email, password_hash):
    """Create a new user"""
    query = """INSERT INTO users (username, email, password) 
               VALUES (%s, %s, %s)"""
    return execute_query(query, (username, email, password_hash), fetch=False)
