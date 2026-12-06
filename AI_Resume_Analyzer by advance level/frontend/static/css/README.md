AI_Resume_Analyzer by advance level
│
├── backend
│   ├── app.py
│   └── resume_parser.py
│
├── frontend
│   ├── templates
│   │   └── index.html
│   └── static
│       └── css
│           └── style.css
│
├── uploads
│   └── resumes
│
├── requirements.txt
└── README.md   ← KEEP HERE
-----------------run cammond------------------------
pip install -r requirements.txt
1....python --version
2....pip --version
3....notepad backend\app.py
4.....notepad backend\resume_parser.p
5....notepad frontend\templates\index.html
6....notepad frontend\static\css\style.css
7.....notepad requirements.txt
8.....notepad README.md
7.....pip install Flask==3.0.3 Werkzeug==3.0.3 pypdf==6.18.1 python-docx==1.2.0
8.....python -c "import flask; print(flask.__version__)"
9.....python backend\app.py
------------------- about--------------------------
🎤 Project Explanation — Simple & Fast
1. Introduction

“My project name is AI Resume Analyzer. It is a web-based application that analyzes student resumes and matches them with a given job description.”

2. Why did I create this project?

“Normally, recruiters have to check many resumes manually. My project helps reduce this work by automatically checking the resumes.”

3. How does it work?

“First, the recruiter enters the job description and uploads one or more resumes. The system reads the resume and extracts the candidate's name, email, phone number and skills.”

Then:

“It compares the skills in the resume with the skills required by the job description.”

Finally:

“It shows the match percentage, matched skills, missing skills and a recommendation based on the configured demo threshold.”

🔄 Simple Flow

Remember this:

Upload → Extract → Compare → Match → Result

You can tell sir:

“The basic flow is Upload, Extract, Compare, Match and Result.”

🛠️ Technologies Used

“I used HTML and CSS for the frontend, Python Flask for the backend, and Python libraries like pypdf and python-docx for reading PDF and DOCX resumes.”

📁 Important Files
File	Purpose
index.html	User interface
style.css	Design
app.py	Connects frontend and backend
resume_parser.py	Reads resumes and extracts information
requirements.txt	Required Python libraries
uploads/resumes	Stores uploaded resumes
README.md	Project documentation
⭐ Main Features

“The main features are multiple resume upload, PDF and DOCX support, candidate detail extraction, skill matching, match percentage, matched skills, missing skills and result generation.”

🎯 One-Minute Explanation

If sir says “Explain your project”, say:

“My project is AI Resume Analyzer. It is a web application that helps analyze resumes according to a job description. The recruiter enters the job description and uploads one or more PDF or DOCX resumes. The system extracts candidate details and skills from the resumes. Then it compares those skills with the skills required by the job description. Finally, it displays the match percentage, matched skills, missing skills and a recommendation. I used HTML and CSS for the frontend, Python Flask for the backend, and pypdf and python-docx for resume processing. The main purpose of this project is to reduce the manual effort involved in initial resume screening.”

🧠 Easy formula to remember

Problem → Input → Processing → Output

Problem
   ↓
Manual resume checking
   ↓
Input
   ↓
Job Description + Resumes
   ↓
Processing
   ↓
Extract skills + Compare skills
   ↓
Output
   ↓
Match % + Matched Skills + Missing Skills

This is short, clear, and suitable for a project viva/demo.

and what i deveplo in this project

Yes 👍 If sir asks “What did you develop in this project?”, give this simple answer:

“I developed a web-based AI Resume Analyzer that automatically analyzes resumes and matches them with a given job description.”

Then explain what you developed:

What I developed
Resume Upload System
Upload PDF and DOCX resumes.
Multiple resumes can be uploaded.
Resume Text Extraction
Extracts text from the uploaded resume.
Uses pypdf for PDF and python-docx for DOCX.
Candidate Information Extraction
Extracts:
Name
Email
Phone number
Skill Detection
Detects technical skills from the resume.
Job Skill Extraction
Reads the job description.
Identifies the required skills.
Resume–Job Matching
Compares resume skills with job-required skills.
Match Percentage
Calculates the percentage of required skills found in the resume.
Matched & Missing Skills
Shows which skills the candidate has.
Shows which skills are missing.
Demo Recommendation
Shows whether the resume meets the configured demo threshold.
🔥 Fast answer for sir

“In this project, I developed a complete resume analysis and job-matching web application. I developed the resume upload, PDF/DOCX text extraction, candidate detail extraction, skill detection, job-skill extraction, skill comparison, match percentage calculation, and matched/missing skill analysis. The final result is displayed through a web interface.”

Easy memory:
Upload → Extract → Detect → Compare → Calculate → Display.