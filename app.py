from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from database import (
    get_all_symptoms, 
    get_all_health_tips, 
    save_contact_message, 
    save_chat_history,
    get_user_by_email,
    create_user
)
from chatbot_logic import process_message
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Home Page
@app.route('/')
def index():
    return render_template('index.html')

# Chatbot Page
@app.route('/chatbot')
def chatbot():
    return render_template('chatbot.html')

# Chatbot API Endpoint
@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400
    
    # Process message and get response
    bot_response = process_message(user_message)
    
    # Save to database if user is logged in
    user_id = session.get('user_id')
    if user_id:
        save_chat_history(user_id, user_message, bot_response)
    
    return jsonify({
        'response': bot_response,
        'timestamp': 'Just now'
    })

# Symptoms Page
@app.route('/symptoms')
def symptoms():
    symptoms_list = get_all_symptoms()
    return render_template('symptoms.html', symptoms=symptoms_list)

# Health Tips Page
@app.route('/health-tips')
def health_tips():
    tips = get_all_health_tips()
    # Group tips by category
    tips_by_category = {}
    for tip in tips:
        category = tip['category']
        if category not in tips_by_category:
            tips_by_category[category] = []
        tips_by_category[category].append(tip)
    return render_template('health-tips.html', tips_by_category=tips_by_category)

# About Page
@app.route('/about')
def about():
    return render_template('about.html')

# Contact Page
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        if all([name, email, message]):
            save_contact_message(name, email, subject, message)
            flash('Your message has been sent successfully!', 'success')
        else:
            flash('Please fill in all required fields.', 'error')
        
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

# Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = get_user_by_email(email)
        
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash('Login successful!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid email or password.', 'error')
    
    return render_template('login.html')

# Register Route
@app.route('/register', methods=['POST'])
def register():
    username = request.form.get('username')
    email = request.form.get('email')
    password = request.form.get('password')
    
    if all([username, email, password]):
        # Check if user already exists
        existing_user = get_user_by_email(email)
        if existing_user:
            flash('Email already registered.', 'error')
        else:
            password_hash = generate_password_hash(password)
            create_user(username, email, password_hash)
            flash('Registration successful! Please login.', 'success')
    else:
        flash('Please fill in all fields.', 'error')
    
    return redirect(url_for('login'))

# Logout Route
@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
