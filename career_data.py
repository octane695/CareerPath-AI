
CAREER_ROLES = {
    "Python Developer": [
        "Python",
        "OOP",
        "SQL",
        "Git",
        "APIs",
        "Problem Solving"
    ],

    "Data Analyst": [
        "Python",
        "SQL",
        "Excel",
        "Statistics",
        "Data Visualization",
        "Power BI"
    ],

    "Frontend Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Git",
        "Responsive Design"
    ]
}


def calculate_skill_match(resume_text, selected_role):
    required_skills = CAREER_ROLES[selected_role]

    resume_lower = resume_text.lower()

    matched = [
        skill for skill in required_skills
        if skill.lower() in resume_lower
    ]

    missing = [
        skill for skill in required_skills
        if skill.lower() not in resume_lower
    ]

    percentage = round(
        len(matched) / len(required_skills) * 100
    )

    return matched, missing, percentage
