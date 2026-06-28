"""
CareerAI - model.py
Enhanced recommendation engine with quiz-based skill assessment and
comprehensive, research-backed career guidance datasets.
"""

# ─────────────────────────────────────────────────────────────
# QUIZ QUESTIONS  (domain-specific diagnostic questions)
# Each question has options; answers feed into level calculation.
# ─────────────────────────────────────────────────────────────

QUIZ_QUESTIONS = {
    'technology': [
        {
            'id': 'q1',
            'text': 'Have you written any programs or scripts before?',
            'options': [
                {'label': 'Never touched code', 'score': 0},
                {'label': 'Yes, basic scripts (Python/JS/HTML)', 'score': 1},
                {'label': 'Yes, built full projects or applications', 'score': 2},
            ]
        },
        {
            'id': 'q2',
            'text': 'Which of these have you worked with?',
            'options': [
                {'label': 'None yet', 'score': 0},
                {'label': 'HTML/CSS or basic Python', 'score': 1},
                {'label': 'Frameworks like React, Django, TensorFlow, etc.', 'score': 2},
            ]
        },
        {
            'id': 'q3',
            'text': 'Have you completed any tech courses or certifications?',
            'options': [
                {'label': 'No formal learning yet', 'score': 0},
                {'label': '1–2 online courses or bootcamp modules', 'score': 1},
                {'label': '3+ courses, certifications or a CS degree', 'score': 2},
            ]
        },
        {
            'id': 'q4',
            'text': 'Do you have any personal or professional projects?',
            'options': [
                {'label': 'No projects yet', 'score': 0},
                {'label': 'A few hobby/practice projects', 'score': 1},
                {'label': 'Live deployed projects or open source contributions', 'score': 2},
            ]
        },
    ],
    'design': [
        {
            'id': 'q1',
            'text': 'Have you used any design tools before?',
            'options': [
                {'label': 'Never, I am just starting', 'score': 0},
                {'label': 'Yes, Canva or basic Photoshop', 'score': 1},
                {'label': 'Yes, Figma, Adobe XD, Illustrator, etc.', 'score': 2},
            ]
        },
        {
            'id': 'q2',
            'text': 'Do you know design principles like typography and color theory?',
            'options': [
                {'label': 'Not really', 'score': 0},
                {'label': 'Basic understanding', 'score': 1},
                {'label': 'Confident and apply them in work', 'score': 2},
            ]
        },
        {
            'id': 'q3',
            'text': 'Have you created designs for any real project or client?',
            'options': [
                {'label': 'No, only personal exploration', 'score': 0},
                {'label': 'Yes, for personal or college projects', 'score': 1},
                {'label': 'Yes, for real clients or companies', 'score': 2},
            ]
        },
        {
            'id': 'q4',
            'text': 'Do you have a portfolio or design showcase?',
            'options': [
                {'label': 'No portfolio yet', 'score': 0},
                {'label': 'A few pieces on Behance or Dribbble', 'score': 1},
                {'label': 'A polished portfolio with multiple projects', 'score': 2},
            ]
        },
    ],
    'business': [
        {
            'id': 'q1',
            'text': 'Do you have knowledge of business fundamentals?',
            'options': [
                {'label': 'No formal business education', 'score': 0},
                {'label': 'Basic understanding of marketing/finance', 'score': 1},
                {'label': 'Strong knowledge or business degree/MBA', 'score': 2},
            ]
        },
        {
            'id': 'q2',
            'text': 'Have you managed a team or project?',
            'options': [
                {'label': 'Never', 'score': 0},
                {'label': 'Yes, small team or college project', 'score': 1},
                {'label': 'Yes, professionally or led a startup', 'score': 2},
            ]
        },
        {
            'id': 'q3',
            'text': 'Do you understand financial statements or business analytics?',
            'options': [
                {'label': 'Not at all', 'score': 0},
                {'label': 'Basic P&L, Excel spreadsheets', 'score': 1},
                {'label': 'Advanced analysis, dashboards, forecasting', 'score': 2},
            ]
        },
        {
            'id': 'q4',
            'text': 'Have you run or contributed to a business/startup?',
            'options': [
                {'label': 'No experience', 'score': 0},
                {'label': 'Contributed to a business or internship', 'score': 1},
                {'label': 'Founded or co-founded a venture', 'score': 2},
            ]
        },
    ],
    'science': [
        {
            'id': 'q1',
            'text': 'What is your science education background?',
            'options': [
                {'label': 'Class 10/12 level only', 'score': 0},
                {'label': 'Pursuing or completed BSc', 'score': 1},
                {'label': 'MSc / PhD level or research publications', 'score': 2},
            ]
        },
        {
            'id': 'q2',
            'text': 'Have you done any lab experiments or research projects?',
            'options': [
                {'label': 'Only school-level experiments', 'score': 0},
                {'label': 'College-level experiments or minor projects', 'score': 1},
                {'label': 'Independent or institutional research', 'score': 2},
            ]
        },
        {
            'id': 'q3',
            'text': 'Are you familiar with research methods and statistics?',
            'options': [
                {'label': 'Not really', 'score': 0},
                {'label': 'Basic statistics and scientific writing', 'score': 1},
                {'label': 'Advanced research design, data analysis', 'score': 2},
            ]
        },
        {
            'id': 'q4',
            'text': 'Have you published or presented any research?',
            'options': [
                {'label': 'No', 'score': 0},
                {'label': 'Presented at college/symposium level', 'score': 1},
                {'label': 'Published in journals or conferences', 'score': 2},
            ]
        },
    ],
    'medical': [
        {
            'id': 'q1',
            'text': 'What is your current education level in medical field?',
            'options': [
                {'label': 'Aspiring - still in school/pre-med', 'score': 0},
                {'label': 'Pursuing MBBS/BPharm/BAMS or paramedical', 'score': 1},
                {'label': 'Completed degree, pursuing PG or practicing', 'score': 2},
            ]
        },
        {
            'id': 'q2',
            'text': 'Have you cleared any medical entrance exams?',
            'options': [
                {'label': 'Not yet, preparing for NEET', 'score': 0},
                {'label': 'Cleared NEET and enrolled in a program', 'score': 1},
                {'label': 'Cleared NEET PG or specialty exams', 'score': 2},
            ]
        },
        {
            'id': 'q3',
            'text': 'Do you have any clinical or hospital experience?',
            'options': [
                {'label': 'None yet', 'score': 0},
                {'label': 'Internship or ward rotations', 'score': 1},
                {'label': 'Residency or professional clinical practice', 'score': 2},
            ]
        },
        {
            'id': 'q4',
            'text': 'Are you familiar with medical coding or healthcare IT?',
            'options': [
                {'label': 'Not aware of it', 'score': 0},
                {'label': 'Basic awareness', 'score': 1},
                {'label': 'Certified or working in healthcare IT/coding', 'score': 2},
            ]
        },
    ],
    'upsc': [
        {
            'id': 'q1',
            'text': 'How long have you been preparing for UPSC?',
            'options': [
                {'label': 'Just starting out', 'score': 0},
                {'label': '6 months – 1.5 years', 'score': 1},
                {'label': '2+ years of dedicated preparation', 'score': 2},
            ]
        },
        {
            'id': 'q2',
            'text': 'Have you completed your NCERT reading (Class 6–12)?',
            'options': [
                {'label': 'Not started yet', 'score': 0},
                {'label': 'Partially done', 'score': 1},
                {'label': 'Fully done and revised', 'score': 2},
            ]
        },
        {
            'id': 'q3',
            'text': 'Have you attempted UPSC Prelims before?',
            'options': [
                {'label': 'No, first attempt upcoming', 'score': 0},
                {'label': 'Attempted but did not clear', 'score': 1},
                {'label': 'Cleared Prelims, appeared for Mains', 'score': 2},
            ]
        },
        {
            'id': 'q4',
            'text': 'Do you regularly practice answer writing for Mains?',
            'options': [
                {'label': 'Not yet', 'score': 0},
                {'label': 'Sometimes, need to improve', 'score': 1},
                {'label': 'Daily practice with feedback', 'score': 2},
            ]
        },
    ],
    'tnpsc': [
        {
            'id': 'q1',
            'text': 'Which TNPSC group are you targeting?',
            'options': [
                {'label': 'Group 4 / VAO (entry level)', 'score': 0},
                {'label': 'Group 2 / 2A (intermediate)', 'score': 1},
                {'label': 'Group 1 (highest level)', 'score': 2},
            ]
        },
        {
            'id': 'q2',
            'text': 'How is your Tamil language proficiency for exams?',
            'options': [
                {'label': 'Need improvement', 'score': 0},
                {'label': 'Moderate, comfortable reading', 'score': 1},
                {'label': 'Strong, can write essays in Tamil', 'score': 2},
            ]
        },
        {
            'id': 'q3',
            'text': 'Have you attempted any TNPSC exam before?',
            'options': [
                {'label': 'No, preparing for first time', 'score': 0},
                {'label': 'Attempted 1–2 times', 'score': 1},
                {'label': 'Qualified in a TNPSC exam previously', 'score': 2},
            ]
        },
        {
            'id': 'q4',
            'text': 'How updated is your Tamil Nadu current affairs knowledge?',
            'options': [
                {'label': 'Rarely follow TN news', 'score': 0},
                {'label': 'Follow occasionally', 'score': 1},
                {'label': 'Daily news reading, thorough TN GK', 'score': 2},
            ]
        },
    ],
    'arts': [
        {
            'id': 'q1',
            'text': 'How long have you been practicing your art form?',
            'options': [
                {'label': 'Just starting, less than 6 months', 'score': 0},
                {'label': '1–3 years of regular practice', 'score': 1},
                {'label': '4+ years, trained or semi-professional', 'score': 2},
            ]
        },
        {
            'id': 'q2',
            'text': 'Have you taken formal training or courses?',
            'options': [
                {'label': 'No formal training', 'score': 0},
                {'label': 'College/hobby classes', 'score': 1},
                {'label': 'Professional art school or certified training', 'score': 2},
            ]
        },
        {
            'id': 'q3',
            'text': 'Have you exhibited or sold your work?',
            'options': [
                {'label': 'No, just personal practice', 'score': 0},
                {'label': 'College exhibitions or small shows', 'score': 1},
                {'label': 'Professional exhibitions or commissioned work', 'score': 2},
            ]
        },
        {
            'id': 'q4',
            'text': 'Are you familiar with digital art tools?',
            'options': [
                {'label': 'Not yet', 'score': 0},
                {'label': 'Basic digital tools (Procreate, Canva)', 'score': 1},
                {'label': 'Advanced tools (Adobe Suite, Blender, etc.)', 'score': 2},
            ]
        },
    ],
}


def score_to_level(total_score):
    """Convert quiz total score to beginner/intermediate/advanced."""
    if total_score <= 2:
        return 'beginner'
    elif total_score <= 5:
        return 'intermediate'
    else:
        return 'advanced'


# ─────────────────────────────────────────────────────────────
# COMPREHENSIVE CAREER RECOMMENDATION DATASET
# Research-backed, updated for 2025/2026
# ─────────────────────────────────────────────────────────────

CAREER_DATA = {

    # ══════════════ TECHNOLOGY ══════════════
    ('technology', 'beginner'): {
        'level_label': 'Beginner',
        'summary': 'Start with programming fundamentals and web basics. Focus on one language first — Python or JavaScript — then build small projects to consolidate learning.',
        'skills': [
            'Python 3 (variables, loops, functions, OOP)',
            'HTML5 & CSS3 (semantic markup, Flexbox, Grid)',
            'JavaScript basics (DOM, events, fetch API)',
            'Git & GitHub (version control)',
            'Command Line basics (Linux/Mac terminal)',
            'Problem solving on HackerRank / LeetCode Easy',
        ],
        'roadmap': [
            'Month 1–2: Python basics + HTML/CSS',
            'Month 3–4: JavaScript + Git',
            'Month 5–6: Build 2–3 projects (portfolio website, calculator, to-do app)',
            'Month 7: Start applying for internships',
        ],
        'online_courses': [
            {'name': 'Python for Everybody – University of Michigan', 'platform': 'Coursera', 'url': 'https://coursera.org/specializations/python'},
            {'name': 'The Web Developer Bootcamp 2024', 'platform': 'Udemy', 'url': 'https://udemy.com/course/the-web-developer-bootcamp/'},
            {'name': 'CS50: Introduction to Computer Science', 'platform': 'edX (Harvard)', 'url': 'https://cs50.harvard.edu/x/'},
            {'name': 'freeCodeCamp Responsive Web Design', 'platform': 'freeCodeCamp', 'url': 'https://freecodecamp.org'},
            {'name': 'JavaScript Algorithms and Data Structures', 'platform': 'freeCodeCamp', 'url': 'https://freecodecamp.org'},
        ],
        'offline_institutions': [
            'NIELIT Pondicherry – Short-term IT courses',
            'Ocean Academy Pondicherry – Python & Web Dev',
            'Top Skill Academy – Web Development Bootcamp',
            'FITA Academy Chennai – Python & Full Stack',
            'Bright Tech Pondicherry – Basics of Programming',
        ],
        'certifications': [
            'Google IT Support Certificate (Coursera)',
            'Microsoft Azure Fundamentals AZ-900',
            'AWS Cloud Practitioner (Free tier available)',
        ],
        'jobs': ['Junior Web Developer', 'Python Intern', 'Front-end Developer Trainee', 'IT Support Analyst'],
        'avg_salary': '₹2.5–4 LPA (entry level)',
    },
    ('technology', 'intermediate'): {
        'level_label': 'Intermediate',
        'summary': 'Deepen into frameworks, databases, and data-oriented skills. Start specialising — web development, data science, or cloud.',
        'skills': [
            'Python (Pandas, NumPy, Flask/Django)',
            'SQL & Databases (PostgreSQL, MySQL)',
            'REST APIs & JSON',
            'React.js or Vue.js (front-end frameworks)',
            'Machine Learning basics (Scikit-learn)',
            'Docker & Linux server administration',
            'Data Visualization (Matplotlib, Plotly, Tableau)',
        ],
        'roadmap': [
            'Month 1–3: Pick a specialization (Web/Data/Cloud)',
            'Month 4–6: Build a full-stack or ML project',
            'Month 7–9: Contribute to open source',
            'Month 10: Apply for full-time roles',
        ],
        'online_courses': [
            {'name': 'Machine Learning Specialization – Andrew Ng', 'platform': 'Coursera', 'url': 'https://coursera.org/specializations/machine-learning-introduction'},
            {'name': 'The Complete SQL Bootcamp', 'platform': 'Udemy', 'url': 'https://udemy.com/course/the-complete-sql-bootcamp/'},
            {'name': 'Full Stack Open 2024', 'platform': 'University of Helsinki (Free)', 'url': 'https://fullstackopen.com/en/'},
            {'name': 'Data Science: Python Pandas & NumPy', 'platform': 'Udemy', 'url': 'https://udemy.com'},
            {'name': 'Google Data Analytics Certificate', 'platform': 'Coursera', 'url': 'https://coursera.org/professional-certificates/google-data-analytics'},
        ],
        'offline_institutions': [
            'Ocean Academy Pondicherry – Data Science & ML',
            'Top Skill Academy – Advanced Python & Django',
            'FITA Academy Chennai – Data Science',
            'Upshot Technologies Pondicherry – Full Stack',
            'NIELIT Pondicherry – Data Analytics',
        ],
        'certifications': [
            'AWS Solutions Architect Associate',
            'Google Professional Data Engineer',
            'Meta Back-End Developer Certificate (Coursera)',
        ],
        'jobs': ['Software Developer', 'Data Analyst', 'Back-end Developer', 'ML Engineer Intern', 'DevOps Trainee'],
        'avg_salary': '₹5–9 LPA',
    },
    ('technology', 'advanced'): {
        'level_label': 'Advanced',
        'summary': 'Specialise deeply in AI/ML, cloud architecture, or system design. Build production-grade systems and contribute to cutting-edge research or senior engineering roles.',
        'skills': [
            'Deep Learning & NLP (TensorFlow, PyTorch, Hugging Face)',
            'Large Language Models (LLM fine-tuning, RAG pipelines)',
            'Cloud Architecture (AWS/GCP/Azure – professional level)',
            'System Design (microservices, distributed systems)',
            'MLOps & CI/CD pipelines',
            'Kubernetes & containerization at scale',
            'Cybersecurity fundamentals',
        ],
        'roadmap': [
            'Month 1–3: LLMs, GenAI, and production ML',
            'Month 4–6: Cloud certifications (professional level)',
            'Month 7–9: Architect and deploy real-world systems',
            'Month 10+: Lead projects, mentor, publish/blog',
        ],
        'online_courses': [
            {'name': 'Deep Learning Specialization – Andrew Ng', 'platform': 'Coursera', 'url': 'https://coursera.org/specializations/deep-learning'},
            {'name': 'LLMOps: Building with Large Language Models', 'platform': 'DeepLearning.AI', 'url': 'https://deeplearning.ai'},
            {'name': 'AWS Certified Solutions Architect – Professional', 'platform': 'Udemy (A. Cloud Guru)', 'url': 'https://udemy.com'},
            {'name': 'System Design Interview – An Insider\'s Guide', 'platform': 'Educative.io', 'url': 'https://educative.io'},
            {'name': 'MLOps Specialization', 'platform': 'Coursera', 'url': 'https://coursera.org/specializations/machine-learning-engineering-for-production-mlops'},
        ],
        'offline_institutions': [
            'Ocean Academy Pondicherry – AI/ML Advanced',
            'IIT Madras Online Degree (Data Science)',
            'NIELIT Pondicherry – Advanced IT Courses',
            'NIT Puducherry – Research Collaborations',
            'Upshot Technologies – Enterprise Solutions Training',
        ],
        'certifications': [
            'AWS Certified Machine Learning Specialty',
            'Google Professional ML Engineer',
            'Azure AI Engineer Associate (AI-102)',
        ],
        'jobs': ['Senior Software Engineer', 'ML Research Engineer', 'Cloud Architect', 'AI Product Manager', 'Tech Lead'],
        'avg_salary': '₹15–40 LPA',
    },

    # ══════════════ DESIGN ══════════════
    ('design', 'beginner'): {
        'level_label': 'Beginner',
        'summary': 'Start with visual fundamentals — color, typography, and composition. Learn Figma (the industry standard) and build your first designs.',
        'skills': [
            'Color Theory & Typography basics',
            'Figma (frames, components, prototyping)',
            'Canva for quick designs',
            'Basic Adobe Photoshop',
            'UI/UX principles (Nielsen\'s heuristics)',
            'Responsive design concepts',
        ],
        'roadmap': [
            'Month 1–2: Design fundamentals + Figma basics',
            'Month 3–4: Recreate real app UIs as practice',
            'Month 5: Build 3 original UI projects',
            'Month 6: Upload to Behance/Dribbble',
        ],
        'online_courses': [
            {'name': 'Google UX Design Certificate', 'platform': 'Coursera', 'url': 'https://coursera.org/professional-certificates/google-ux-design'},
            {'name': 'Figma for UX Design – Beginners', 'platform': 'Udemy', 'url': 'https://udemy.com/course/figma-ux-ui-design-user-experience-tutorial-course/'},
            {'name': 'Design for Beginners', 'platform': 'Skillshare', 'url': 'https://skillshare.com'},
            {'name': 'Intro to UI/UX Design', 'platform': 'freeCodeCamp (YouTube)', 'url': 'https://youtube.com/freecodecamp'},
        ],
        'offline_institutions': [
            'Top Skill Academy Pondicherry – UI/UX Design',
            'FITA Academy Chennai – Graphic Design',
            'NIELIT Pondicherry – DTP & Multimedia',
            'Bright Tech Pondicherry – Design Basics',
            'Arena Animation Pondicherry',
        ],
        'certifications': [
            'Google UX Design Professional Certificate',
            'Figma Certification (Figma Academy)',
            'Adobe Certified Professional – Photoshop',
        ],
        'jobs': ['UI/UX Design Intern', 'Graphic Design Trainee', 'Junior Visual Designer', 'Social Media Designer'],
        'avg_salary': '₹2–4 LPA',
    },
    ('design', 'intermediate'): {
        'level_label': 'Intermediate',
        'summary': 'Move into user research, interaction design, and advanced prototyping. Learn design systems and work on real client briefs.',
        'skills': [
            'Advanced Figma (Auto-layout, Variables, Dev Mode)',
            'User Research (interviews, usability testing)',
            'Adobe Illustrator & Photoshop',
            'Interaction Design & Micro-animations',
            'Design Systems (building component libraries)',
            'Accessibility (WCAG 2.1)',
        ],
        'roadmap': [
            'Month 1–2: User research methods',
            'Month 3–4: Build a design system from scratch',
            'Month 5–6: Case studies with full UX process',
            'Month 7: Freelance or agency role',
        ],
        'online_courses': [
            {'name': 'Advanced UX Research & Strategy', 'platform': 'Interaction Design Foundation', 'url': 'https://interaction-design.org'},
            {'name': 'Graphic Design Masterclass', 'platform': 'Udemy', 'url': 'https://udemy.com/course/graphic-design-masterclass-everything-you-need-to-know/'},
            {'name': 'Adobe XD Full Course', 'platform': 'LinkedIn Learning', 'url': 'https://linkedin.com/learning'},
            {'name': 'Design Systems with Figma', 'platform': 'Zero to Mastery (Udemy)', 'url': 'https://udemy.com'},
        ],
        'offline_institutions': [
            'Bright Tech Pondicherry – Advanced Graphic Design',
            'NIELIT Pondicherry – Multimedia Design',
            'FITA Academy Chennai – UI/UX Advanced',
            'Arena Animation Pondicherry',
            'Ocean Academy – Web Design & Front-End',
        ],
        'certifications': [
            'Interaction Design Foundation UX Certification',
            'Adobe Certified Expert (ACE)',
            'Nielsen Norman Group UX Certification',
        ],
        'jobs': ['UX Designer', 'UI Designer', 'Product Designer', 'Brand Identity Designer', 'Web Designer'],
        'avg_salary': '₹5–10 LPA',
    },
    ('design', 'advanced'): {
        'level_label': 'Advanced',
        'summary': 'Lead design strategy, build scalable systems, and mentor teams. Move toward product leadership or creative direction.',
        'skills': [
            'Product Strategy & Design Thinking',
            'Motion Design (After Effects, Rive)',
            '3D Design & Blender',
            'UX Writing & Content Strategy',
            'Design Leadership & Team Management',
            'Business metrics tied to design (OKRs, KPIs)',
        ],
        'roadmap': [
            'Month 1–3: Lead a full product design project end-to-end',
            'Month 4–6: Build a motion or 3D design reel',
            'Month 7+: Speak at design events, write case studies',
        ],
        'online_courses': [
            {'name': 'Advanced Motion Design', 'platform': 'Skillshare', 'url': 'https://skillshare.com'},
            {'name': '3D Modeling in Blender', 'platform': 'Udemy', 'url': 'https://udemy.com/course/blendertutorial/'},
            {'name': 'UX Strategy & Design Leadership', 'platform': 'Interaction Design Foundation', 'url': 'https://interaction-design.org'},
        ],
        'offline_institutions': [
            'Bright Tech Pondicherry – 3D Animation & Motion',
            'NIELIT – Advanced Multimedia',
            'French Institute of Pondicherry – Visual Arts',
            'NID (National Institute of Design) – Workshops',
        ],
        'certifications': [
            'NN/g UX Master Certificate',
            'Google UX Leadership Certificate',
            'Adobe Certified Master',
        ],
        'jobs': ['Senior UX Designer', 'Product Design Lead', 'Creative Director', 'Design Manager', 'Head of Design'],
        'avg_salary': '₹15–35 LPA',
    },

    # ══════════════ BUSINESS ══════════════
    ('business', 'beginner'): {
        'level_label': 'Beginner',
        'summary': 'Understand business fundamentals — marketing, finance, and communication. Start with MS Office and basic digital tools.',
        'skills': [
            'MS Office (Excel, Word, PowerPoint)',
            'Business Communication (email, presentation)',
            'Basic Digital Marketing (SEO, Social Media)',
            'Accounting basics (Tally ERP)',
            'Customer service & CRM basics',
            'Introduction to Entrepreneurship',
        ],
        'roadmap': [
            'Month 1–2: MS Office + Business Communication',
            'Month 3–4: Digital Marketing fundamentals',
            'Month 5: Tally + basic accounting',
            'Month 6: Apply for marketing or admin roles',
        ],
        'online_courses': [
            {'name': 'Business Foundations Specialization', 'platform': 'Coursera (Wharton)', 'url': 'https://coursera.org/specializations/wharton-business-foundations'},
            {'name': 'Google Digital Marketing & E-commerce', 'platform': 'Coursera', 'url': 'https://coursera.org/professional-certificates/google-digital-marketing-ecommerce'},
            {'name': 'Introduction to Marketing', 'platform': 'Coursera (Wharton)', 'url': 'https://coursera.org/learn/wharton-marketing'},
            {'name': 'Excel for Beginners', 'platform': 'Microsoft Learn (Free)', 'url': 'https://learn.microsoft.com'},
        ],
        'offline_institutions': [
            'Pondicherry University – BBA Program',
            'Kanchi Mamunivar Govt College – Commerce',
            'Career Craft Academy Pondicherry',
            'Bright Tech – Tally ERP Training',
            'NIIT Pondicherry – Business IT',
        ],
        'certifications': [
            'Google Digital Marketing Certificate',
            'HubSpot Marketing Certification (Free)',
            'Tally ERP 9 Certificate',
        ],
        'jobs': ['Marketing Executive', 'Business Development Trainee', 'Sales Associate', 'Office Administrator'],
        'avg_salary': '₹2.5–4 LPA',
    },
    ('business', 'intermediate'): {
        'level_label': 'Intermediate',
        'summary': 'Develop project management, data-driven decision making, and leadership skills. Prepare for managerial roles.',
        'skills': [
            'Project Management (Agile, Scrum, Trello, Jira)',
            'Business Analytics (Google Analytics, Power BI)',
            'Financial Modelling (Excel advanced)',
            'Sales Strategy & CRM (Salesforce basics)',
            'Leadership & Team Management',
            'Market Research & Competitor Analysis',
        ],
        'roadmap': [
            'Month 1–3: PMP/Scrum certification prep',
            'Month 4–6: Business Analytics tools',
            'Month 7–9: Lead a project in current role',
        ],
        'online_courses': [
            {'name': 'Google Project Management Certificate', 'platform': 'Coursera', 'url': 'https://coursera.org/professional-certificates/google-project-management'},
            {'name': 'Business Analytics Specialization', 'platform': 'Coursera (Wharton)', 'url': 'https://coursera.org/specializations/business-analytics'},
            {'name': 'MBA Core Curriculum', 'platform': 'edX (various IVY)', 'url': 'https://edx.org'},
            {'name': 'Power BI from Beginner to Advanced', 'platform': 'Udemy', 'url': 'https://udemy.com'},
        ],
        'offline_institutions': [
            'Pondicherry University – MBA',
            'FITA Academy – Digital Marketing Advanced',
            'Career Craft Academy – Management Training',
            'Upshot Technologies – Business Analytics',
        ],
        'certifications': [
            'PMP (Project Management Professional)',
            'Scrum Master Certification (CSM)',
            'Google Analytics Individual Qualification',
        ],
        'jobs': ['Project Manager', 'Business Analyst', 'Marketing Manager', 'Operations Manager', 'HR Executive'],
        'avg_salary': '₹6–12 LPA',
    },
    ('business', 'advanced'): {
        'level_label': 'Advanced',
        'summary': 'Lead organisations, drive strategy, and launch ventures. Focus on entrepreneurship, consulting, or executive leadership.',
        'skills': [
            'Strategic Management & Corporate Finance',
            'Venture Capital & Fundraising',
            'Mergers & Acquisitions basics',
            'Executive Communication & Board Presentation',
            'Organisational Design',
            'Global Business & Supply Chain Strategy',
        ],
        'roadmap': [
            'Month 1–3: MBA electives or exec education',
            'Month 4–6: Build or advise a startup',
            'Month 7+: CXO mentorship programs',
        ],
        'online_courses': [
            {'name': 'Entrepreneurship Specialization', 'platform': 'Coursera (Wharton)', 'url': 'https://coursera.org/specializations/wharton-entrepreneurship'},
            {'name': 'Strategic Leadership & Management', 'platform': 'Coursera (UIUC)', 'url': 'https://coursera.org'},
            {'name': 'Finance for Non-Finance Managers', 'platform': 'Coursera', 'url': 'https://coursera.org'},
        ],
        'offline_institutions': [
            'Pondicherry University – Executive MBA',
            'MSME Tool Room Pondicherry – Entrepreneurship',
            'IIM Executive Programs (online/weekend)',
            'Career Craft Academy – Leadership Programs',
        ],
        'certifications': [
            'CFA Level 1 (Finance)',
            'IIBA Business Analysis Certification',
            'Harvard Business School Online – CORe',
        ],
        'jobs': ['CEO/COO', 'Strategy Consultant', 'General Manager', 'Entrepreneur', 'VP Business Development'],
        'avg_salary': '₹20–60 LPA',
    },

    # ══════════════ SCIENCE ══════════════
    ('science', 'beginner'): {
        'level_label': 'Beginner',
        'summary': 'Build strong foundations in your chosen science stream — Biology, Chemistry, Physics, or Environmental Science. Learn research basics.',
        'skills': [
            'Scientific Method & Research Basics',
            'Statistics & Data Interpretation',
            'Laboratory Safety & Techniques',
            'Scientific Writing & Report Making',
            'MS Excel for Data (basic)',
            'Biology/Chemistry/Physics core concepts',
        ],
        'roadmap': [
            'Year 1: Complete BSc core subjects',
            'Year 2: Minor research project or lab work',
            'Year 3: Paper reading, symposium participation',
        ],
        'online_courses': [
            {'name': 'Introduction to Biology (MIT OCW)', 'platform': 'MIT OpenCourseWare (Free)', 'url': 'https://ocw.mit.edu'},
            {'name': 'Chemistry Basics', 'platform': 'Khan Academy (Free)', 'url': 'https://khanacademy.org'},
            {'name': 'Data Analysis & Statistics for Science', 'platform': 'Coursera', 'url': 'https://coursera.org/learn/data-analysis-tools'},
            {'name': 'NPTEL Science Courses', 'platform': 'NPTEL (Free, IIT)', 'url': 'https://nptel.ac.in'},
        ],
        'offline_institutions': [
            'Pondicherry University – BSc Programs',
            'Govt Arts College Pondicherry',
            'Tagore Arts College Pondicherry',
            'Achariya Arts & Science College',
        ],
        'certifications': [
            'CSIR NET Junior Research Fellowship (JRF)',
            'GATE (Graduate Aptitude Test in Engineering)',
        ],
        'jobs': ['Lab Technician', 'Research Assistant', 'Science Teacher', 'Field Researcher'],
        'avg_salary': '₹2–4 LPA',
    },
    ('science', 'intermediate'): {
        'level_label': 'Intermediate',
        'summary': 'Develop research methodology, computational skills, and domain expertise. Work on guided research projects.',
        'skills': [
            'Python/R for Scientific Computing',
            'Statistical Modelling (SPSS, R)',
            'Research Design & Experimental Methods',
            'Literature Review & Academic Writing',
            'Data Visualization for Science',
            'Bioinformatics basics (if Life Sciences)',
        ],
        'roadmap': [
            'Month 1–3: Python/R for data + NPTEL coursework',
            'Month 4–8: Work on a research paper',
            'Month 9–12: Submit to a journal or conference',
        ],
        'online_courses': [
            {'name': 'Research Methods & Statistics', 'platform': 'NPTEL (Free)', 'url': 'https://nptel.ac.in'},
            {'name': 'Data Analysis with Python', 'platform': 'Coursera (IBM)', 'url': 'https://coursera.org/learn/data-analysis-with-python'},
            {'name': 'Bioinformatics Specialization', 'platform': 'Coursera (UCSD)', 'url': 'https://coursera.org/specializations/bioinformatics'},
        ],
        'offline_institutions': [
            'Pondicherry University – MSc Research',
            'JIPMER Research Programs Pondicherry',
            'French Institute of Pondicherry',
            'NIT Puducherry – Research',
        ],
        'certifications': [
            'CSIR NET Qualified',
            'GATE Score for M.Tech/PhD admission',
            'IELTS/GRE for abroad research programs',
        ],
        'jobs': ['Junior Research Scientist', 'Lab Manager', 'Science Content Writer', 'R&D Analyst'],
        'avg_salary': '₹3.5–7 LPA',
    },
    ('science', 'advanced'): {
        'level_label': 'Advanced',
        'summary': 'Lead independent research, publish in high-impact journals, and pursue academic or industrial R&D positions.',
        'skills': [
            'Advanced Research Design & Grant Writing',
            'High-Impact Journal Publication',
            'Computational Biology / Advanced Physics',
            'Research Supervision & Mentoring',
            'Science Communication (media, TEDx)',
            'IP & Patent Filing basics',
        ],
        'roadmap': [
            'Year 1–3: PhD research + publications',
            'Year 3–5: Post-doc or Industry R&D transition',
        ],
        'online_courses': [
            {'name': 'Science Communication', 'platform': 'Coursera', 'url': 'https://coursera.org'},
            {'name': 'Grant Writing', 'platform': 'Coursera (Johns Hopkins)', 'url': 'https://coursera.org'},
            {'name': 'Advanced Research Methods', 'platform': 'NPTEL', 'url': 'https://nptel.ac.in'},
        ],
        'offline_institutions': [
            'Pondicherry University – PhD Programs',
            'JIPMER Pondicherry – Medical Research PhD',
            'French Institute of Pondicherry – Research',
            'NIT Puducherry – PhD Engineering/Science',
        ],
        'certifications': [
            'Post-Doctoral Fellowship (DST/DBT)',
            'SERB Research Grant',
            'Fulbright Fellowship for Research',
        ],
        'jobs': ['Research Scientist', 'Professor / Assistant Professor', 'R&D Manager', 'Science Policy Advisor', 'Senior Research Fellow'],
        'avg_salary': '₹8–20 LPA',
    },

    # ══════════════ MEDICAL ══════════════
    ('medical', 'beginner'): {
        'level_label': 'Beginner (Pre-Medical / NEET Aspirant)',
        'summary': 'Focus on Biology, Chemistry, and Physics for NEET. Build discipline in daily study and test-taking strategy.',
        'skills': [
            'NEET Biology (NCERT Class 11 & 12 – complete)',
            'Physical & Organic Chemistry',
            'Physics for NEET',
            'Medical Terminology basics',
            'Anatomy basics (Grey\'s Anatomy overview)',
            'Time management & mock test strategy',
        ],
        'roadmap': [
            'Month 1–4: Complete NCERT Bio, Chem, Physics',
            'Month 5–8: Topic-wise practice tests',
            'Month 9–12: Full mock tests + revision cycles',
        ],
        'online_courses': [
            {'name': 'NEET Preparation – Biology', 'platform': 'Khan Academy (Free)', 'url': 'https://khanacademy.org'},
            {'name': 'NEET Complete Prep', 'platform': 'Unacademy', 'url': 'https://unacademy.com'},
            {'name': 'NEET Full Course', 'platform': 'BYJU\'s', 'url': 'https://byjus.com/neet/'},
            {'name': 'Medical Terminology', 'platform': 'Coursera', 'url': 'https://coursera.org/learn/medical-terminology'},
        ],
        'offline_institutions': [
            'JIPMER Pondicherry – Reference & Guidance',
            'Mahatma Gandhi Medical College Pondicherry',
            'Pondicherry Institute of Medical Sciences (PIMS)',
            'Sri Venkateshwaraa Medical College',
            'Allen/Aakash NEET Coaching (nearby centres)',
        ],
        'certifications': ['NEET UG Qualification', 'Medical Coding Foundation (AAPC)'],
        'jobs': ['Medical Student', 'Hospital Intern', 'Pre-med Research Volunteer'],
        'avg_salary': '₹1.5–3 LPA (during training)',
    },
    ('medical', 'intermediate'): {
        'level_label': 'Intermediate (MBBS / Allied Health)',
        'summary': 'Focus on clinical skills, pharmacology, and patient care. Explore medical coding and healthcare IT as parallel skills.',
        'skills': [
            'Clinical Examination Skills',
            'Pharmacology (drug classifications, dosages)',
            'Medical Coding (ICD-10, CPT)',
            'Patient Communication & Ethics',
            'Basic Surgical Assistance',
            'Electronic Health Records (EHR)',
        ],
        'roadmap': [
            'Year 1–2: Clinical rotations + theory',
            'Year 3: Medical coding certification alongside MBBS',
            'Year 4: Internship + USMLE/NEXT prep or PG prep',
        ],
        'online_courses': [
            {'name': 'Medical Coding Certification Prep (CPC)', 'platform': 'AAPC Online', 'url': 'https://aapc.com'},
            {'name': 'Clinical Pharmacology', 'platform': 'Coursera', 'url': 'https://coursera.org'},
            {'name': 'Healthcare IT Fundamentals', 'platform': 'Coursera (Johns Hopkins)', 'url': 'https://coursera.org'},
            {'name': 'NEXT / USMLE Step 1 Prep', 'platform': 'Marrow / Amboss', 'url': 'https://marrow.com'},
        ],
        'offline_institutions': [
            'JIPMER Pondicherry – Clinical Training',
            'PIMS Pondicherry',
            'Kasturba Medical College',
            'Indira Gandhi Medical College',
            'Apollo Hospitals Medical Coding Training',
        ],
        'certifications': [
            'CPC – Certified Professional Coder (AAPC)',
            'ACLS / BLS Certification',
            'NABH Healthcare Quality Certificate',
        ],
        'jobs': ['Medical Officer', 'House Surgeon', 'Medical Coder', 'Clinical Data Associate', 'Pharmacist'],
        'avg_salary': '₹4–9 LPA',
    },
    ('medical', 'advanced'): {
        'level_label': 'Advanced (PG / Specialization)',
        'summary': 'Pursue postgraduate specialization, research, or surgical training. Explore teaching or healthcare administration.',
        'skills': [
            'Specialty Clinical Skills (as per branch)',
            'Medical Research & Clinical Trials',
            'Advanced Diagnostics & Imaging Interpretation',
            'Healthcare Administration & Hospital Management',
            'Publication & Grant Writing',
            'Telemedicine & Digital Health',
        ],
        'roadmap': [
            'NEET PG Prep: 6 months dedicated',
            'MD/MS: 3 years specialization',
            'Super-specialty (DM/MCh) optional',
        ],
        'online_courses': [
            {'name': 'Clinical Research Foundation', 'platform': 'Coursera', 'url': 'https://coursera.org'},
            {'name': 'Healthcare Management', 'platform': 'edX (MIT)', 'url': 'https://edx.org'},
            {'name': 'AI in Medicine', 'platform': 'Coursera (Stanford)', 'url': 'https://coursera.org/learn/ai-for-medical-diagnosis'},
        ],
        'offline_institutions': [
            'JIPMER Pondicherry – PG Programs',
            'PIMS Pondicherry – Specialty Departments',
            'Mahatma Gandhi Medical College – PG',
            'Manipal Hospital – Residency Programs',
        ],
        'certifications': [
            'DNB (Diplomate of National Board)',
            'MRCP / MRCS (UK – for abroad)',
            'Fellowship in Minimal Access Surgery',
        ],
        'jobs': ['Specialist Doctor', 'Consultant', 'Medical Superintendent', 'Clinical Research Director', 'Professor of Medicine'],
        'avg_salary': '₹15–50 LPA',
    },

    # ══════════════ UPSC ══════════════
    ('upsc', 'beginner'): {
        'level_label': 'Foundation Stage',
        'summary': 'Build conceptual clarity through NCERT books. Understand the exam pattern and develop daily newspaper reading habits.',
        'skills': [
            'NCERT Books (Class 6–12) – History, Geography, Polity, Economy',
            'The Hindu / Indian Express daily reading',
            'Indian Polity (Laxmikant)',
            'Geography – Physical & Human (NCERT + Majid Husain)',
            'Modern History (Bipin Chandra / Spectrum)',
            'Economy (NCERT + Ramesh Singh)',
        ],
        'roadmap': [
            'Month 1–3: Complete NCERT 6–12 (all subjects)',
            'Month 4–6: Standard reference books',
            'Month 7–9: Monthly current affairs revision',
            'Month 10–12: First mock prelims attempt',
        ],
        'online_courses': [
            {'name': 'UPSC Foundation Course – GS Paper 1', 'platform': 'Unacademy', 'url': 'https://unacademy.com/upsc'},
            {'name': 'UPSC CSE Preparation', 'platform': 'BYJU\'s', 'url': 'https://byjus.com/ias/'},
            {'name': 'Mrunal Economy for UPSC', 'platform': 'YouTube (Free)', 'url': 'https://youtube.com/mrunal0307'},
            {'name': 'Vision IAS PT 365', 'platform': 'Vision IAS Online', 'url': 'https://visionias.in'},
        ],
        'offline_institutions': [
            'Shankar IAS Academy Pondicherry',
            'Elite IAS Pondicherry',
            'Career Launcher Pondicherry',
            'Pondicherry University – History/Polity foundation',
        ],
        'certifications': ['N/A – Focus on UPSC Prelims qualification'],
        'jobs': ['IAS / IPS / IFS (target)', 'State Service Officer'],
        'avg_salary': '₹56,100/month (Level 10 basic – IAS Grade Pay + DA)',
    },
    ('upsc', 'intermediate'): {
        'level_label': 'Prelims + Mains Preparation',
        'summary': 'Focus on CSAT, optional subject selection, and structured answer writing for Mains.',
        'skills': [
            'CSAT – Comprehension, Logical Reasoning, Maths',
            'Essay Paper (GS Paper 1 strategy)',
            'Optional Subject (History / Sociology / PSIR / Geography – pick one)',
            'Ethics (GS Paper 4 – Lexicon by Chronicle)',
            'Answer writing – 150/250 word formats',
            'Previous year paper analysis',
        ],
        'roadmap': [
            'Month 1–3: CSAT + Optional subject foundation',
            'Month 4–6: Daily answer writing (1 Mains question/day)',
            'Month 7: Full Prelims test series',
            'Month 8–12: Post-Prelims Mains intensive',
        ],
        'online_courses': [
            {'name': 'UPSC CSE Full Course', 'platform': 'Unacademy', 'url': 'https://unacademy.com/upsc'},
            {'name': 'ForumIAS Mains Answer Writing', 'platform': 'ForumIAS', 'url': 'https://forumias.com'},
            {'name': 'Vajiram & Ravi Yellow Books', 'platform': 'Vajiram Online', 'url': 'https://vajiramandravi.com'},
            {'name': 'CSAT Preparation', 'platform': 'Testbook', 'url': 'https://testbook.com'},
        ],
        'offline_institutions': [
            'Shankar IAS Academy Pondicherry',
            'Vision IAS Coaching Pondicherry',
            'Elite IAS Pondicherry',
        ],
        'certifications': ['UPSC Prelims Qualified'],
        'jobs': ['IAS / IPS / IFS / IRS / IFS (Forest)', 'Group A Central Services'],
        'avg_salary': '₹56,100–₹2,50,000/month depending on post',
    },
    ('upsc', 'advanced'): {
        'level_label': 'Mains + Interview Stage',
        'summary': 'Polish Mains answer writing, master essay, and prepare intensively for the UPSC Personality Test (Interview).',
        'skills': [
            'Advanced Mains Answer Writing (structure, flow)',
            'Essay writing (both English & Hindi)',
            'Personality Test – DAF analysis, current events',
            'Mock interview practice',
            'Optional Subject mastery',
            'Current affairs in depth (6-month backlog)',
        ],
        'roadmap': [
            'Month 1–3: Daily answer writing + essay mocks',
            'Month 4: Full Mains Test Series',
            'Month 5–6: DAF filling + intensive interview prep',
        ],
        'online_courses': [
            {'name': 'UPSC Interview Guidance', 'platform': 'Vajiram & Ravi Online', 'url': 'https://vajiramandravi.com'},
            {'name': 'ForumIAS Mains Test Series', 'platform': 'ForumIAS', 'url': 'https://forumias.com'},
            {'name': 'Insights IAS Mock Interview', 'platform': 'Insights on India', 'url': 'https://insightsonindia.com'},
        ],
        'offline_institutions': [
            'Shankar IAS Academy Pondicherry – Mains batch',
            'Vision IAS Pondicherry – Interview Guidance',
            'Elite IAS Pondicherry',
        ],
        'certifications': ['UPSC Mains Qualified', 'Final Merit List Selection'],
        'jobs': ['IAS', 'IPS', 'IFS (Foreign/Forest)', 'IRS', 'IAAS', 'Central Services Group A'],
        'avg_salary': '₹56,100–₹2,50,000+/month with DA, HRA, perks',
    },

    # ══════════════ TNPSC ══════════════
    ('tnpsc', 'beginner'): {
        'level_label': 'Foundation – Group 4 / VAO Level',
        'summary': 'Focus on Tamil GK, General Knowledge, and basic aptitude. Tamil medium candidates have an advantage. Start with 6th–10th TNSCERT books.',
        'skills': [
            'Tamil Language (Grammar, Literature)',
            'Tamil Nadu History & Culture',
            'General Knowledge (India & World)',
            'Basic Maths & Aptitude (10th level)',
            'Science & Technology basics',
            'Current Affairs (Tamil Nadu focus)',
        ],
        'roadmap': [
            'Month 1–2: TNSCERT Social Science (6th–10th)',
            'Month 3–4: Tamil Grammar + GK',
            'Month 5–6: Practice tests + mock exams',
        ],
        'online_courses': [
            {'name': 'TNPSC Group 4 Complete Prep', 'platform': 'Suresh IAS Academy Online', 'url': 'https://sureshias.com'},
            {'name': 'TN GK & Current Affairs', 'platform': 'Testbook', 'url': 'https://testbook.com'},
            {'name': 'TNPSC Study Materials', 'platform': 'Race Institute App', 'url': 'https://raceinstitute.in'},
            {'name': 'Free TNPSC Tests', 'platform': 'Winmeen (Free App)', 'url': 'https://tnpscwinmeen.com'},
        ],
        'offline_institutions': [
            'Suresh IAS Academy Pondicherry',
            'Race Institute Pondicherry',
            'TNPSCHub Coaching',
            'Pondicherry Govt Free Coaching Centre',
        ],
        'certifications': ['TNPSC Group 4 / VAO Selection'],
        'jobs': ['Village Administrative Officer (VAO)', 'Junior Assistant', 'Typist Grade II', 'Bill Collector'],
        'avg_salary': '₹19,500–₹35,000/month (Grade Pay + DA)',
    },
    ('tnpsc', 'intermediate'): {
        'level_label': 'Intermediate – Group 2 / 2A Level',
        'summary': 'Strengthen current affairs, science & technology, and polity. Prepare for both Prelims and Mains (Group 2 Mains is descriptive).',
        'skills': [
            'TN Polity & Governance',
            'Science & Technology (TNSCERT + current)',
            'Indian Economy & TN Economy',
            'Current Affairs (TN + National)',
            'Aptitude (higher difficulty)',
            'General Tamil (advanced grammar)',
        ],
        'roadmap': [
            'Month 1–3: 11th–12th TNSCERT all subjects',
            'Month 4–6: Current affairs monthly + TNPSC test series',
            'Month 7: Mains descriptive writing practice',
        ],
        'online_courses': [
            {'name': 'TNPSC Group 2 Complete Course', 'platform': 'Suresh IAS Online', 'url': 'https://sureshias.com'},
            {'name': 'Group 2 Mains Preparation', 'platform': 'Race Institute', 'url': 'https://raceinstitute.in'},
            {'name': 'Current Affairs Monthly Digest', 'platform': 'Vision IAS / Suresh IAS', 'url': 'https://sureshias.com'},
        ],
        'offline_institutions': [
            'Race Institute Pondicherry',
            'Suresh IAS Academy Pondicherry',
            'TNPSCHub',
            'Elite Academy Pondicherry',
        ],
        'certifications': ['TNPSC Group 2 / 2A Selection'],
        'jobs': ['Sub-Inspector of Police', 'Revenue Officer', 'Junior Inspector', 'Executive Officer'],
        'avg_salary': '₹35,400–₹67,000/month',
    },
    ('tnpsc', 'advanced'): {
        'level_label': 'Advanced – Group 1 Level',
        'summary': 'Master all TNPSC topics at depth. Group 1 Mains has 6 descriptive papers. Prepare for interview (Oral Test) as well.',
        'skills': [
            'Advanced TN History, Art & Culture',
            'Tamil Literature (Sangam, Bhakti period)',
            'Indian Administrative Law',
            'Policy Analysis & Governance',
            'Descriptive Essay Writing (Tamil & English)',
            'Oral Test (Interview) preparation',
        ],
        'roadmap': [
            'Month 1–4: All 6 paper subjects + previous years',
            'Month 5–6: Mains Test Series (descriptive)',
            'Month 7: Interview prep + mock oral tests',
        ],
        'online_courses': [
            {'name': 'TNPSC Group 1 Full Course', 'platform': 'Suresh IAS', 'url': 'https://sureshias.com'},
            {'name': 'Tamil Literature Special', 'platform': 'NPTEL / Tamil Nadu e-Learning', 'url': 'https://nptel.ac.in'},
            {'name': 'Group 1 Mains Test Series', 'platform': 'Race Institute', 'url': 'https://raceinstitute.in'},
        ],
        'offline_institutions': [
            'Race Institute Pondicherry – Group 1 Special Batch',
            'Suresh IAS Academy Pondicherry',
            'Vision IAS Pondicherry',
            'Elite Academy Pondicherry',
        ],
        'certifications': ['TNPSC Group 1 Selection (DSP / Deputy Collector / etc.)'],
        'jobs': ['Deputy Collector', 'Deputy Superintendent of Police', 'District Employment Officer', 'Assistant Commissioner'],
        'avg_salary': '₹56,100–₹1,77,500/month',
    },

    # ══════════════ ARTS ══════════════
    ('arts', 'beginner'): {
        'level_label': 'Beginner',
        'summary': 'Explore your art form — visual art, music, dance, or theatre. Focus on fundamentals and daily creative practice.',
        'skills': [
            'Drawing & Sketching (basic forms, shading)',
            'Color Theory & Composition',
            'Art History Overview',
            'Basic Photography / Digital Art (Procreate)',
            'Art Journaling & Ideation',
            'Exposure to different mediums (watercolor, acrylic)',
        ],
        'roadmap': [
            'Month 1–3: Daily sketching (30 minutes/day)',
            'Month 4–6: Try 2–3 different mediums',
            'Month 7–9: Create a series of 10 works',
            'Month 10–12: Upload to Instagram/Behance',
        ],
        'online_courses': [
            {'name': 'Drawing for Beginners', 'platform': 'Udemy', 'url': 'https://udemy.com/course/the-ultimate-drawing-course-beginner-to-advanced/'},
            {'name': 'Art Fundamentals', 'platform': 'Skillshare', 'url': 'https://skillshare.com'},
            {'name': 'Intro to Graphic Arts', 'platform': 'Coursera (CalArts)', 'url': 'https://coursera.org/learn/fundamentals-of-graphic-design'},
            {'name': 'Procreate for Beginners', 'platform': 'YouTube / Skillshare', 'url': 'https://skillshare.com'},
        ],
        'offline_institutions': [
            'Govt College of Arts Pondicherry',
            'Tagore Arts College Pondicherry',
            'Pondicherry University – Fine Arts Dept.',
            'French Institute of Pondicherry – Art Workshops',
        ],
        'certifications': [
            'Certificate in Fine Arts (Govt College of Arts)',
            'Adobe Certified Professional – Photoshop',
        ],
        'jobs': ['Freelance Illustrator', 'Art Tutor', 'Content Creator', 'Social Media Designer'],
        'avg_salary': '₹1.5–3 LPA (freelance potential higher)',
    },
    ('arts', 'intermediate'): {
        'level_label': 'Intermediate',
        'summary': 'Build a portfolio, explore digital tools, and start selling or exhibiting your work. Develop a consistent artistic style.',
        'skills': [
            'Digital Illustration (Adobe Illustrator, Procreate)',
            'Portrait & Figure Drawing',
            'Painting (Oil, Watercolor, Gouache)',
            'Portfolio Building & Presentation',
            'Art Pricing & Freelancing basics',
            'Photography for Artists (documenting work)',
        ],
        'roadmap': [
            'Month 1–3: Digital art tools mastery',
            'Month 4–6: Build a 20-piece portfolio',
            'Month 7–9: First exhibition or online shop (Etsy)',
            'Month 10–12: Commission work + teaching',
        ],
        'online_courses': [
            {'name': 'Digital Illustration Mastery', 'platform': 'Skillshare', 'url': 'https://skillshare.com'},
            {'name': 'Fine Arts – Painting & Composition', 'platform': 'Coursera', 'url': 'https://coursera.org'},
            {'name': 'Graphic Design Bootcamp', 'platform': 'Udemy', 'url': 'https://udemy.com'},
        ],
        'offline_institutions': [
            'Govt College of Arts Pondicherry – BFA',
            'Pondicherry University – Fine Arts',
            'Bright Tech Pondicherry – Graphic Design',
        ],
        'certifications': [
            'BFA Degree',
            'Adobe Certified Expert',
            'Art & Design Diploma (NIELIT)',
        ],
        'jobs': ['Illustrator', 'Graphic Artist', 'Art Director (Junior)', 'Visual Content Creator'],
        'avg_salary': '₹3–7 LPA',
    },
    ('arts', 'advanced'): {
        'level_label': 'Advanced',
        'summary': 'Establish yourself as a professional artist, curator, or art educator. Explore gallery representation and international exposure.',
        'skills': [
            'Gallery Curation & Exhibition Management',
            'Art Business & Intellectual Property',
            'Advanced 3D Sculpting / Motion Art (Blender)',
            'Artist Statement & PR Writing',
            'Grant Applications for Artists',
            'International Art Market Understanding',
        ],
        'roadmap': [
            'Month 1–6: MFA or advanced diploma',
            'Month 7–12: Solo exhibition + international submission',
            'Year 2: Residency programs or gallery tie-ups',
        ],
        'online_courses': [
            {'name': 'Art Curation & Museum Studies', 'platform': 'Coursera', 'url': 'https://coursera.org'},
            {'name': 'Advanced 3D in Blender', 'platform': 'Udemy', 'url': 'https://udemy.com/course/blendertutorial/'},
            {'name': 'The Business of Art', 'platform': 'Skillshare', 'url': 'https://skillshare.com'},
        ],
        'offline_institutions': [
            'Govt College of Arts Pondicherry – MFA',
            'French Institute of Pondicherry – Residency',
            'Pondicherry University – Fine Arts Advanced',
        ],
        'certifications': [
            'MFA (Master of Fine Arts)',
            'Art Therapist Certification',
            'International Art Market Certificate (Sotheby\'s Institute)',
        ],
        'jobs': ['Professional Artist', 'Gallery Curator', 'Art Director', 'Art Professor', 'Creative Consultant'],
        'avg_salary': '₹6–20 LPA (highly variable)',
    },
}


def get_quiz_questions(domain):
    """Return quiz questions for a given domain."""
    return QUIZ_QUESTIONS.get(domain.lower(), QUIZ_QUESTIONS.get('technology', []))


def recommend(interest, quiz_answers, career_goal, domain):
    """
    Main recommendation function.
    quiz_answers: list of integer scores (one per question)
    Returns: dict with full recommendation data.
    """
    total_score = sum(int(a) for a in quiz_answers)
    skill_level = score_to_level(total_score)

    key = (domain.lower(), skill_level)
    result = CAREER_DATA.get(key, CAREER_DATA.get(('technology', 'beginner')))

    return {
        'career': career_goal,
        'domain': domain.upper(),
        'skill_level': skill_level,
        'level_label': result.get('level_label', skill_level.capitalize()),
        'summary': result.get('summary', ''),
        'skills': result.get('skills', []),
        'roadmap': result.get('roadmap', []),
        'online_courses': result.get('online_courses', []),
        'offline_institutions': result.get('offline_institutions', []),
        'certifications': result.get('certifications', []),
        'jobs': result.get('jobs', []),
        'avg_salary': result.get('avg_salary', 'Varies'),
    }


def chatbot_reply(message):
    message = message.lower()
    responses = {
        'hello': '👋 Hi there! I am CareerAI. Ask me anything about career paths, courses, exams, or institutions in Pondicherry!',
        'hi': '👋 Hello! How can I guide your career today?',
        'upsc': '🏛️ UPSC is the gateway to IAS, IPS, IFS and more. Start with NCERT books (6–12), The Hindu newspaper daily, and Laxmikant for Polity. Use the Dashboard to get a personalized UPSC roadmap!',
        'tnpsc': '📋 TNPSC recruits for Group 1, 2, 2A, and 4 Tamil Nadu state government roles. Focus on TNSCERT books, Tamil GK, and current affairs. Race Institute and Suresh IAS in Pondicherry are excellent choices.',
        'neet': '🩺 NEET is your gateway to MBBS, BDS, BAMS. Focus heavily on NCERT Biology (your 80% weight), Physical + Organic Chemistry, and NEET Physics. Aim for 550+ to get into government colleges.',
        'medical': '🏥 For a medical career, clear NEET for MBBS. Alternatively, explore B.Pharm, BAMS, GNM Nursing, or Medical Coding (CPC certification) as allied health routes.',
        'python': '🐍 Python is the #1 language for data science, web development, and automation! Start with Python for Everybody on Coursera, then build small projects. Ocean Academy in Pondicherry offers great Python courses.',
        'career': '🎯 Go to the Dashboard, take the interactive quiz, and get your personalised career roadmap including skills, courses, offline institutes, and salary insights!',
        'course': '📚 I recommend Coursera, Udemy, NPTEL (free!), and edX for online learning. For offline: Ocean Academy, Top Skill Academy, FITA, NIELIT — all in Pondicherry!',
        'pondicherry': '🏙️ Pondicherry has great institutions: JIPMER (Medical), Pondicherry University, NIELIT, Ocean Academy, Top Skill Academy, Shankar IAS, Race Institute, French Institute and more!',
        'linkedin': '💼 Add your LinkedIn profile in the Profile page. A great LinkedIn profile with certifications significantly increases your job visibility!',
        'job': '💼 Check the Profile page — we match your certifications to live job openings! Certifications like AWS, CPC, PMP, and Google certificates are highly sought after.',
        'certification': '🏆 Certifications boost your resume! Google, AWS, and AAPC certifications are in high demand. Add yours in the Profile page to see matching jobs.',
        'salary': '💰 Salaries vary by domain and experience. Tech roles: ₹4–40 LPA. Medical: ₹4–50 LPA. Government (IAS): ₹56,000+/month. Go to Dashboard to see your domain\'s salary range!',
        'recommend': '🚀 Head to the Dashboard! Answer 4 quick quiz questions about your background and get a 100% personalised career roadmap with skills, courses, institutes, certifications, and job roles!',
        'data science': '📊 Data Science is booming! Learn Python, SQL, Machine Learning, and Statistics. Andrew Ng\'s Machine Learning course on Coursera is the gold standard to start.',
        'machine learning': '🤖 Machine Learning requires Python, Maths (Linear Algebra + Statistics), and frameworks like Scikit-learn and TensorFlow. Start with Andrew Ng\'s specialization on Coursera.',
        'design': '🎨 UI/UX Design is a top career! Learn Figma first, then understand user research. Google\'s UX Design Certificate on Coursera is an excellent starting point.',
        'figma': '✏️ Figma is the industry-standard design tool. It\'s free to start! Try Google\'s UX Design Certificate on Coursera which includes hands-on Figma training.',
        'help': '🙋 I can help with: career guidance, UPSC/TNPSC/NEET tips, course recommendations, Pondicherry institutions, salary info, certifications, and more! What do you need?',
        'bye': '👋 Goodbye! Best of luck on your career journey! Remember — every expert was once a beginner. You got this! 🎯',
        'thank': '😊 You\'re welcome! Feel free to return anytime. Your career success is my mission!',
        'iit': '🎓 For IIT, clear JEE Main + JEE Advanced. Use Physics Wallah, Allen, or BYJU\'s. Focus on Maths, Physics, Chemistry. IIT Madras also offers a free online BSc in Data Science!',
        'mba': '📈 For MBA, prepare for CAT/MAT/XAT. Pondicherry University offers an excellent MBA. IIM programs are available online too. Build work experience before applying to top schools.',
    }

    for keyword, reply in responses.items():
        if keyword in message:
            return reply

    return "🤖 I'm here to guide your career! Ask me about UPSC, TNPSC, NEET, Tech, Design, Business, Arts, courses, or institutions in Pondicherry. Type 'help' to see all I can assist with! 😊"
