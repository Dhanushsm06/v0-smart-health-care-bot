-- Create Database
CREATE DATABASE IF NOT EXISTS healthcare_bot;
USE healthcare_bot;

-- Users Table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Contact Messages Table
CREATE TABLE IF NOT EXISTS contact_messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    subject VARCHAR(200),
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Chat History Table
CREATE TABLE IF NOT EXISTS chat_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    user_message TEXT NOT NULL,
    bot_response TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);

-- Symptoms Table
CREATE TABLE IF NOT EXISTS symptoms (
    id INT AUTO_INCREMENT PRIMARY KEY,
    symptom_name VARCHAR(100) NOT NULL,
    description TEXT,
    possible_conditions TEXT,
    recommendations TEXT
);

-- Health Tips Table
CREATE TABLE IF NOT EXISTS health_tips (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(50) NOT NULL,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert Sample Symptoms Data
INSERT INTO symptoms (symptom_name, description, possible_conditions, recommendations) VALUES
('Headache', 'Pain in the head or upper neck', 'Tension headache, Migraine, Dehydration, Stress', 'Rest in a dark room, stay hydrated, take over-the-counter pain relievers'),
('Fever', 'Body temperature above 98.6°F (37°C)', 'Infection, Flu, Cold, COVID-19', 'Rest, stay hydrated, take fever reducers, seek medical help if above 103°F'),
('Cough', 'Sudden expulsion of air from lungs', 'Common cold, Allergies, Asthma, Bronchitis', 'Stay hydrated, use honey for soothing, avoid irritants'),
('Fatigue', 'Extreme tiredness and lack of energy', 'Poor sleep, Anemia, Depression, Thyroid issues', 'Get adequate sleep, exercise regularly, eat balanced diet'),
('Nausea', 'Feeling of sickness with urge to vomit', 'Food poisoning, Motion sickness, Pregnancy, Medication side effects', 'Eat bland foods, stay hydrated, rest, avoid strong odors');

-- Insert Sample Health Tips
INSERT INTO health_tips (category, title, content) VALUES
('Nutrition', 'Eat a Balanced Diet', 'Include fruits, vegetables, whole grains, lean proteins, and healthy fats in your daily meals. Aim for at least 5 servings of fruits and vegetables per day.'),
('Exercise', 'Stay Active Daily', 'Aim for at least 30 minutes of moderate exercise daily. This can include walking, cycling, swimming, or any activity you enjoy.'),
('Mental Health', 'Practice Mindfulness', 'Take 10 minutes daily to meditate or practice deep breathing. This helps reduce stress and improve mental clarity.'),
('Sleep', 'Get Quality Sleep', 'Adults need 7-9 hours of sleep per night. Maintain a consistent sleep schedule and create a relaxing bedtime routine.'),
('Hydration', 'Drink Enough Water', 'Aim for 8 glasses (64 oz) of water daily. Proper hydration supports all body functions and helps maintain energy levels.');

-- Insert Sample User (password is 'password123' - hashed)
INSERT INTO users (username, email, password) VALUES
('demo_user', 'demo@example.com', 'pbkdf2:sha256:600000$demo$hashedpassword');
