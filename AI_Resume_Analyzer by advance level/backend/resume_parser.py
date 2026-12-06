import os
import re

from pypdf import PdfReader
from docx import Document


# ==========================================
# PDF TEXT EXTRACTION
# ==========================================

def extract_text_from_pdf(file_path):

    text = ""

    reader = PdfReader(file_path)

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


# ==========================================
# DOCX TEXT EXTRACTION
# ==========================================

def extract_text_from_docx(file_path):

    text = ""

    document = Document(file_path)

    for paragraph in document.paragraphs:

        if paragraph.text.strip():
            text += paragraph.text + "\n"

    return text


# ==========================================
# RESUME TEXT EXTRACTION
# ==========================================

def extract_resume_text(file_path):

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":

        return extract_text_from_pdf(file_path)

    elif extension == ".docx":

        return extract_text_from_docx(file_path)

    else:

        raise ValueError("Unsupported resume format")


# ==========================================
# EMAIL EXTRACTION
# ==========================================

def extract_email(text):

    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return "Not found"


# ==========================================
# PHONE EXTRACTION
# ==========================================

def extract_phone(text):

    pattern = r'(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)'

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return "Not found"


# ==========================================
# NAME EXTRACTION
# ==========================================

def extract_name(text):

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    if not lines:
        return "Not found"


    # Look for "Name:"

    for line in lines[:10]:

        if re.match(
            r'^(name|candidate name)\s*[:\-]',
            line,
            re.IGNORECASE
        ):

            name = re.split(
                r'[:\-]',
                line,
                maxsplit=1
            )[1].strip()

            return name


    # Otherwise use the first reasonable line

    for line in lines[:10]:

        if (
            len(line.split()) <= 5
            and "@" not in line
            and not re.search(r'\d{7,}', line)
            and len(line) <= 60
        ):

            return line


    return "Not found"


# ==========================================
# SKILLS
# ==========================================

SKILLS = [

    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",

    "HTML",
    "CSS",
    "React",
    "Node.js",
    "Flask",
    "Django",

    "SQL",
    "MySQL",
    "MongoDB",
    "PostgreSQL",

    "Excel",
    "Power BI",
    "Tableau",

    "Pandas",
    "NumPy",

    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "NLP",
    "Natural Language Processing",

    "Scikit-learn",
    "TensorFlow",
    "PyTorch",

    "Git",
    "GitHub",

    "AWS",
    "Azure",
    "Docker",

    "Spring Boot",
    "Hibernate",
    "J2EE",
    "JDBC",
    "REST API",
    "Microservices",
    "Maven",
    "Oracle"
]


# ==========================================
# SKILL EXTRACTION
# ==========================================

def extract_skills(text):

    found_skills = []

    text_lower = text.lower()

    for skill in SKILLS:

        if skill.lower() in text_lower:

            found_skills.append(skill)

    return found_skills


# ==========================================
# CANDIDATE DETAILS
# ==========================================

def extract_candidate_details(text):

    return {

        "name": extract_name(text),

        "email": extract_email(text),

        "phone": extract_phone(text),

        "skills": extract_skills(text)

    }


# ==========================================
# JOB SKILLS
# ==========================================

def extract_job_skills(job_description):

    return extract_skills(job_description)


# ==========================================
# RESUME + JOB MATCHING
# ==========================================

def match_resume_with_job(
    resume_text,
    job_description
):

    resume_skills = extract_skills(resume_text)

    job_skills = extract_job_skills(job_description)

    matched_skills = []

    missing_skills = []


    for skill in job_skills:

        if skill in resume_skills:

            matched_skills.append(skill)

        else:

            missing_skills.append(skill)


    # Calculate match percentage

    if len(job_skills) > 0:

        match_percentage = (
            len(matched_skills)
            / len(job_skills)
        ) * 100

    else:

        match_percentage = 0


    return {

        "resume_skills": resume_skills,

        "job_skills": job_skills,

        "matched_skills": matched_skills,

        "missing_skills": missing_skills,

        "match_percentage":
            round(match_percentage, 2)

    }


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    print("Resume Parser Module Ready")