from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import model
import json
import os

app = Flask(__name__)
app.secret_key = 'careerai_ultra_secret_2025'

USERS_FILE = 'users.json'
JOBS_FILE = 'jobs.json'


def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            content = f.read().strip()
            if not content:
                return {}
            return json.loads(content)
    return {}


def save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=4)


def load_jobs():
    if os.path.exists(JOBS_FILE):
        with open(JOBS_FILE, 'r') as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    return []


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        users = load_users()
        if email in users and users[email]['password'] == password:
            session['user'] = email
            return redirect(url_for('home'))
        return render_template('login.html', error='Invalid email or password!')
    return render_template('login.html')


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        users = load_users()
        if email in users:
            return render_template('signup.html', error='Email already registered!')
        users[email] = {
            'name': name,
            'email': email,
            'password': password,
            'linkedin': '',
            'certifications': [],
            'interest': '',
            'domain': ''
        }
        save_users(users)
        session['user'] = email
        return redirect(url_for('home'))
    return render_template('signup.html')


@app.route('/home')
def home():
    if 'user' not in session:
        return redirect(url_for('login'))
    users = load_users()
    user = users[session['user']]
    return render_template('home.html', user=user)


@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    users = load_users()
    user = users[session['user']]
    recommendation = None
    quiz_questions = None

    if request.method == 'POST':
        action = request.form.get('action', '')

        if action == 'load_quiz':
            # Step 1: User selected domain + interest + goal, load quiz
            domain = request.form.get('domain', 'technology')
            interest = request.form.get('interest', '')
            career_goal = request.form.get('career_goal', '')
            quiz_questions = model.get_quiz_questions(domain)
            return render_template(
                'dashboard.html',
                user=user,
                quiz_questions=quiz_questions,
                domain=domain,
                interest=interest,
                career_goal=career_goal,
                recommendation=None
            )

        elif action == 'submit_quiz':
            # Step 2: Quiz answers submitted, generate recommendation
            domain = request.form.get('domain', 'technology')
            interest = request.form.get('interest', '')
            career_goal = request.form.get('career_goal', '')

            # Collect quiz answers (q1, q2, q3, q4)
            quiz_questions_list = model.get_quiz_questions(domain)
            quiz_answers = []
            for q in quiz_questions_list:
                score = int(request.form.get(q['id'], 0))
                quiz_answers.append(score)

            recommendation = model.recommend(interest, quiz_answers, career_goal, domain)

            # Save user's domain and interest
            users[session['user']]['interest'] = interest
            users[session['user']]['domain'] = domain
            save_users(users)

    return render_template('dashboard.html', user=user, recommendation=recommendation, quiz_questions=quiz_questions)


@app.route('/get_quiz_questions', methods=['POST'])
def get_quiz_questions_api():
    """API endpoint to return quiz questions for a domain (AJAX)."""
    data = request.get_json()
    domain = data.get('domain', 'technology')
    questions = model.get_quiz_questions(domain)
    return jsonify({'questions': questions})


@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user' not in session:
        return redirect(url_for('login'))
    users = load_users()
    user = users[session['user']]
    jobs = load_jobs()
    notifications = []

    if request.method == 'POST':
        linkedin = request.form.get('linkedin', '')
        cert = request.form.get('certification', '')
        users[session['user']]['linkedin'] = linkedin
        if cert and cert not in users[session['user']]['certifications']:
            users[session['user']]['certifications'].append(cert)
        save_users(users)
        user = users[session['user']]

    for job in jobs:
        for cert in user.get('certifications', []):
            if cert.lower() in job['required_skill'].lower():
                if job not in notifications:
                    notifications.append(job)

    return render_template('profile.html', user=user, notifications=notifications)


@app.route('/chatbot', methods=['POST'])
def chatbot():
    user_message = request.json.get('message', '').lower()
    response = model.chatbot_reply(user_message)
    return jsonify({'reply': response})


@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('index'))


if __name__ == '__main__':
    if not os.path.exists(JOBS_FILE):
        jobs = [
            {"title": "Python Developer", "company": "TCS Pondicherry", "required_skill": "Python"},
            {"title": "Full Stack Web Developer", "company": "Wipro Pondicherry", "required_skill": "HTML"},
            {"title": "Data Analyst", "company": "Infosys Chennai", "required_skill": "Data Analysis"},
            {"title": "UI/UX Designer", "company": "Zoho Chennai", "required_skill": "Figma"},
            {"title": "Machine Learning Engineer", "company": "CTS Chennai", "required_skill": "Machine Learning"},
            {"title": "Digital Marketing Specialist", "company": "Local Startup Pondicherry", "required_skill": "Digital Marketing"},
            {"title": "Medical Coder (CPC)", "company": "Apollo Hospitals", "required_skill": "Medical"},
            {"title": "Civil Services Officer", "company": "Government of India", "required_skill": "UPSC"},
            {"title": "State Government Officer", "company": "Govt of Tamil Nadu", "required_skill": "TNPSC"},
            {"title": "Cloud Solutions Architect", "company": "Amazon Web Services", "required_skill": "AWS"},
            {"title": "Business Analyst", "company": "Accenture Chennai", "required_skill": "Business"},
            {"title": "Graphic Designer", "company": "Freshworks Chennai", "required_skill": "Design"},
            {"title": "Research Scientist", "company": "JIPMER Pondicherry", "required_skill": "Science"},
            {"title": "Art Director", "company": "JWT Advertising", "required_skill": "Arts"},
        ]
        with open(JOBS_FILE, 'w') as f:
            json.dump(jobs, f, indent=4)

    app.run(debug=True)