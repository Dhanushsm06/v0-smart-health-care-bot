import re
from datetime import datetime

# Health-related keywords and responses
HEALTH_RESPONSES = {
    'headache': {
        'response': "I'm sorry to hear you have a headache. Here are some suggestions:\n\n"
                   "1. Rest in a quiet, dark room\n"
                   "2. Stay hydrated - drink plenty of water\n"
                   "3. Apply a cold or warm compress\n"
                   "4. Try over-the-counter pain relievers like ibuprofen or acetaminophen\n\n"
                   "If your headache is severe, sudden, or accompanied by fever, stiff neck, or confusion, please seek immediate medical attention.",
        'severity': 'moderate'
    },
    'fever': {
        'response': "Fever can be a sign that your body is fighting an infection. Here's what you can do:\n\n"
                   "1. Rest and get plenty of sleep\n"
                   "2. Stay well hydrated with water, juice, or broth\n"
                   "3. Take fever-reducing medication like acetaminophen\n"
                   "4. Use a light blanket if you have chills\n\n"
                   "Seek immediate medical care if fever is above 103°F (39.4°C), lasts more than 3 days, or is accompanied by severe symptoms.",
        'severity': 'high'
    },
    'cold': {
        'response': "Common cold symptoms can be managed with these tips:\n\n"
                   "1. Get plenty of rest\n"
                   "2. Stay hydrated with warm fluids\n"
                   "3. Use saline nasal drops for congestion\n"
                   "4. Honey can help soothe a sore throat (not for children under 1)\n"
                   "5. Use a humidifier to add moisture to the air\n\n"
                   "Most colds resolve within 7-10 days. See a doctor if symptoms worsen or persist.",
        'severity': 'low'
    },
    'cough': {
        'response': "For cough relief, try these remedies:\n\n"
                   "1. Stay hydrated - warm liquids can help\n"
                   "2. Use honey to soothe your throat\n"
                   "3. Try over-the-counter cough suppressants\n"
                   "4. Use a humidifier\n"
                   "5. Avoid irritants like smoke\n\n"
                   "If your cough lasts more than 3 weeks, produces blood, or is accompanied by shortness of breath, consult a doctor.",
        'severity': 'moderate'
    },
    'stomach': {
        'response': "For stomach issues, consider these suggestions:\n\n"
                   "1. Eat bland foods (BRAT diet: bananas, rice, applesauce, toast)\n"
                   "2. Stay hydrated with clear fluids\n"
                   "3. Avoid dairy, fatty, or spicy foods\n"
                   "4. Try ginger tea for nausea\n"
                   "5. Rest and avoid strenuous activity\n\n"
                   "Seek medical attention if you have severe pain, bloody stool, or symptoms lasting more than a few days.",
        'severity': 'moderate'
    },
    'stress': {
        'response': "Managing stress is important for your overall health. Here are some tips:\n\n"
                   "1. Practice deep breathing exercises\n"
                   "2. Try meditation or mindfulness\n"
                   "3. Exercise regularly\n"
                   "4. Get adequate sleep (7-9 hours)\n"
                   "5. Talk to friends, family, or a professional\n"
                   "6. Limit caffeine and alcohol\n\n"
                   "If stress is significantly impacting your daily life, consider speaking with a mental health professional.",
        'severity': 'moderate'
    },
    'sleep': {
        'response': "Good sleep hygiene can improve your rest:\n\n"
                   "1. Stick to a consistent sleep schedule\n"
                   "2. Create a relaxing bedtime routine\n"
                   "3. Keep your bedroom cool, dark, and quiet\n"
                   "4. Avoid screens 1 hour before bed\n"
                   "5. Limit caffeine after noon\n"
                   "6. Exercise regularly, but not close to bedtime\n\n"
                   "If sleep problems persist for more than a few weeks, consult a healthcare provider.",
        'severity': 'low'
    },
    'anxiety': {
        'response': "Here are some strategies to help manage anxiety:\n\n"
                   "1. Practice deep breathing (4-7-8 technique)\n"
                   "2. Try progressive muscle relaxation\n"
                   "3. Exercise regularly\n"
                   "4. Limit caffeine and alcohol\n"
                   "5. Challenge negative thoughts\n"
                   "6. Stay connected with supportive people\n\n"
                   "If anxiety is interfering with your daily life, please consider speaking with a mental health professional.",
        'severity': 'moderate'
    },
    'diet': {
        'response': "Here are some healthy eating guidelines:\n\n"
                   "1. Eat plenty of fruits and vegetables (5+ servings daily)\n"
                   "2. Choose whole grains over refined grains\n"
                   "3. Include lean proteins (fish, poultry, beans)\n"
                   "4. Limit processed foods and added sugars\n"
                   "5. Stay hydrated with water\n"
                   "6. Practice portion control\n\n"
                   "For personalized dietary advice, consider consulting a registered dietitian.",
        'severity': 'low'
    },
    'exercise': {
        'response': "Regular exercise is crucial for health. Here are some tips:\n\n"
                   "1. Aim for 150 minutes of moderate activity per week\n"
                   "2. Include strength training 2+ times per week\n"
                   "3. Start slowly and gradually increase intensity\n"
                   "4. Find activities you enjoy\n"
                   "5. Stay hydrated during exercise\n"
                   "6. Warm up before and cool down after\n\n"
                   "Consult a doctor before starting a new exercise program if you have health concerns.",
        'severity': 'low'
    }
}

# Greeting patterns
GREETINGS = ['hello', 'hi', 'hey', 'greetings', 'good morning', 'good afternoon', 'good evening']

# Default responses
DEFAULT_RESPONSES = [
    "I'm here to help with health-related questions. Could you describe your symptoms or health concerns?",
    "I didn't quite understand that. Can you tell me more about how you're feeling?",
    "I'm a health assistant bot. Please describe your symptoms or ask about health topics like nutrition, exercise, or sleep.",
]

def get_greeting_response():
    """Return a greeting response"""
    hour = datetime.now().hour
    if hour < 12:
        time_greeting = "Good morning"
    elif hour < 17:
        time_greeting = "Good afternoon"
    else:
        time_greeting = "Good evening"
    
    return f"{time_greeting}! I'm your Smart Healthcare Assistant. How can I help you today? You can ask me about symptoms, health tips, nutrition, exercise, or any health-related concerns."

def process_message(user_message):
    """Process user message and return appropriate response"""
    message = user_message.lower().strip()
    
    # Check for greetings
    for greeting in GREETINGS:
        if greeting in message:
            return get_greeting_response()
    
    # Check for health-related keywords
    for keyword, data in HEALTH_RESPONSES.items():
        if keyword in message:
            return data['response']
    
    # Check for emergency keywords
    emergency_keywords = ['emergency', 'heart attack', 'stroke', 'can\'t breathe', 'severe pain', 'unconscious']
    for keyword in emergency_keywords:
        if keyword in message:
            return ("⚠️ EMERGENCY ALERT ⚠️\n\n"
                   "If you or someone else is experiencing a medical emergency, please:\n\n"
                   "1. Call emergency services immediately (911 in US)\n"
                   "2. Do not delay seeking professional medical help\n"
                   "3. Stay calm and follow emergency operator instructions\n\n"
                   "This chatbot cannot provide emergency medical assistance.")
    
    # Check for thank you
    if 'thank' in message:
        return "You're welcome! Take care of your health. Is there anything else I can help you with?"
    
    # Check for goodbye
    if any(word in message for word in ['bye', 'goodbye', 'see you']):
        return "Goodbye! Take care of your health. Feel free to come back anytime you need health advice."
    
    # Default response
    import random
    return random.choice(DEFAULT_RESPONSES)
