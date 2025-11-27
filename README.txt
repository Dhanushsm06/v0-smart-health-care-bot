===========================================
    SMART HEALTHCARE BOT - SETUP GUIDE
===========================================

PROJECT STRUCTURE
-----------------
smart-healthcare-bot/
├── static/
│   └── css/
│       └── style.css
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── chatbot.html
│   ├── symptoms.html
│   ├── health-tips.html
│   ├── about.html
│   ├── contact.html
│   └── login.html
├── app.py
├── database.py
├── chatbot_logic.py
├── database_setup.sql
└── requirements.txt


SETUP INSTRUCTIONS
------------------

STEP 1: Install Python
- Download Python 3.8+ from https://python.org
- During installation, check "Add Python to PATH"

STEP 2: Install MySQL
- Download MySQL from https://mysql.com
- OR use XAMPP/WAMP which includes MySQL
- Remember your MySQL root password

STEP 3: Create Virtual Environment
Open terminal/command prompt in the project folder:

    python -m venv venv

Activate virtual environment:
- Windows: venv\Scripts\activate
- Mac/Linux: source venv/bin/activate

STEP 4: Install Dependencies

    pip install -r requirements.txt

STEP 5: Setup Database
Open MySQL command line and run:

    mysql -u root -p < database_setup.sql

Or copy the contents of database_setup.sql and run in phpMyAdmin.

STEP 6: Configure Database Connection
Edit database.py and update:
- 'user': your MySQL username (usually 'root')
- 'passwd': your MySQL password
- 'host': 'localhost'

STEP 7: Run the Application

    python app.py

STEP 8: Access the Website
Open browser and go to: http://localhost:5000


PAGES OVERVIEW
--------------
1. Home (/) - Landing page with features
2. Chatbot (/chatbot) - AI health assistant
3. Symptoms (/symptoms) - Symptom checker
4. Health Tips (/health-tips) - Wellness tips
5. About (/about) - Project information
6. Contact (/contact) - Contact form
7. Login (/login) - User authentication


TROUBLESHOOTING
---------------
1. "Module not found" error:
   - Make sure virtual environment is activated
   - Run: pip install -r requirements.txt

2. Database connection error:
   - Check MySQL is running
   - Verify credentials in database.py

3. Port 5000 in use:
   - Change port in app.py: app.run(port=5001)


CONTACT
-------
For any issues, refer to your project guide.


===========================================
