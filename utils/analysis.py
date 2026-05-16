import re

# Predefined skills for each job role
ROLE_SKILLS = {
    "Data Analyst": [
        "sql", "excel", "python", "tableau", "power bi", "pandas", 
        "statistics", "data visualization", "etl", "a/b testing", "matplotlib", "seaborn"
    ],
    "Data Scientist": [
        "machine learning", "python", "r", "sql", "pandas", "scikit-learn", 
        "deep learning", "statistics", "nlp", "tensorflow", "pytorch", "keras"
    ],
    "Python Developer": [
        "python", "django", "flask", "fastapi", "rest", "sql", 
        "git", "docker", "unit testing", "linux", "apis", "pytest"
    ],
    "Web Developer": [
        "html", "css", "javascript", "react", "node.js", "git", 
        "apis", "responsive design", "typescript", "sql", "mongodb", "vue", "angular"
    ],
    "Machine Learning Engineer": [
        "machine learning", "python", "pytorch", "tensorflow", "deep learning", 
        "sql", "docker", "scikit-learn", "mlops", "aws", "cloud", "kubernetes"
    ],
    "Software Engineer": [
        "python", "java", "c++", "c#", "sql", "git", "data structures", 
        "algorithms", "system design", "ci/cd", "docker", "aws", "agile"
    ]
}

def analyze_resume(text: str, role: str) -> dict:
    """
    Analyzes the extracted resume text against a specified job role.
    
    Args:
        text (str): Extracted text from the resume.
        role (str): The target job role.
        
    Returns:
        dict: A dictionary containing ATS score, found skills, missing skills, and recommendations.
    """
    # Normalize text: convert to lowercase and remove non-alphanumeric (keep spaces)
    normalized_text = text.lower()
    
    expected_skills = ROLE_SKILLS.get(role, [])
    found_skills = []
    missing_skills = []
    
    if not expected_skills:
        return {
            "score": 0,
            "strength": "Unknown",
            "found_skills": [],
            "missing_skills": [],
            "recommendations": ["Selected role has no predefined skills."]
        }
    
    # Check for skill presence
    for skill in expected_skills:
        # Use regex for exact word boundary match where applicable
        # Escape skill to handle things like c++
        pattern = r'\b' + re.escape(skill) + r'\b'
        # Special case for things like "node.js" or "c++"
        if "+" in skill or "." in skill or "#" in skill:
            if skill in normalized_text:
                found_skills.append(skill)
            else:
                missing_skills.append(skill)
        elif re.search(pattern, normalized_text):
            found_skills.append(skill)
        else:
            missing_skills.append(skill)
            
    # Calculate score
    score = int((len(found_skills) / len(expected_skills)) * 100)
    
    # Determine Resume Strength
    if score >= 80:
        strength = "Excellent"
    elif score >= 60:
        strength = "Good"
    elif score >= 40:
        strength = "Average"
    else:
        strength = "Needs Improvement"
        
    # Generate recommendations
    recommendations = []
    if missing_skills:
        # Suggest top missing skills
        top_missing = missing_skills[:3]
        formatted_missing = ", ".join([s.title() for s in top_missing])
        recommendations.append(f"🔹 Consider adding these highly requested skills for {role}: **{formatted_missing}**.")
    
    if score < 50:
        recommendations.append("🔹 Your resume is missing many core keywords for this role. Try tailoring your experience section to highlight these skills.")
    elif score < 80:
        recommendations.append("🔹 Good start! Adding a few more targeted keywords can boost your ATS match rate.")
    else:
        recommendations.append("🔹 Great job! Your resume is highly optimized for this role.")
        
    if len(text.split()) < 150:
        recommendations.append("🔹 Your resume seems a bit short. Make sure to detail your relevant projects and experiences with measurable outcomes.")

    return {
        "score": score,
        "strength": strength,
        "found_skills": [s.title() for s in found_skills],
        "missing_skills": [s.title() for s in missing_skills],
        "recommendations": recommendations
    }
