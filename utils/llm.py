import requests
import json

# Placeholder - actual key should be passed to functions
OPENROUTER_API_KEY_DEFAULT = "YOUR_OPENROUTER_API_KEY"

def compare_resumes(text1, text2, job_role, api_key=None):

    # Use passed api_key or default
    active_key = api_key if api_key else OPENROUTER_API_KEY_DEFAULT

    prompt = f"""
    Compare these two resumes for the role of {job_role}.

    Resume 1:
    {text1}

    Resume 2:
    {text2}

    Give:
    - Match percentage
    - Skills comparison
    - Strengths
    - Weaknesses
    - Final recommendation
    """

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {active_key}",
            "Content-Type": "application/json"
        },
        data=json.dumps({
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        })
    )

    result = response.json()

    return result["choices"][0]["message"]["content"]


def analyze_resume_detailed(resume_text: str, job_role: str, api_key=None) -> str:

    # Use passed api_key or default
    active_key = api_key if api_key else OPENROUTER_API_KEY_DEFAULT

    prompt = f"""
You are an ATS resume expert and recruiter.

Analyze the following resume in detail.

Provide scores for:

- Keywords (out of 20)
- Formatting & Structure (out of 20)
- Skills Relevance (out of 20)
- Work Experience Quality (out of 20)
- Education & Certifications (out of 10)
- ATS Compatibility (out of 10)

Also identify:

- Missing keywords
- Weak bullet points
- Poor formatting
- Generic statements
- Missing measurable achievements

Suggest improvements for every section.

Provide:
- 8 to 10 high-impact missing keywords
- Better action verbs
- Quantifiable improvements

Rewrite 2 weak bullet points:

Before:
(original text)

After:
(improved text)

Resume:
{resume_text}

Target Job Role:
{job_role}
"""

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {active_key}",
            "Content-Type": "application/json"
        },
        data=json.dumps({
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        })
    )

    result = response.json()

    return result["choices"][0]["message"]["content"]


def generate_interview_questions(resume_text: str, job_role: str, api_key=None) -> str:

    # Use passed api_key or default
    active_key = api_key if api_key else OPENROUTER_API_KEY_DEFAULT

    prompt = f"""
You are a technical interviewer.

Based on the resume and job role,
generate:

- 5 technical interview questions
- 3 behavioral interview questions
- 2 HR interview questions

Keep the difficulty moderate.

Resume:
{resume_text}

Job Role:
{job_role}
"""

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {active_key}",
            "Content-Type": "application/json"
        },
        data=json.dumps({
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        })
    )

    result = response.json()

    return result["choices"][0]["message"]["content"]


def optimize_resume(resume_text: str, job_description: str, api_key=None) -> str:

    # Use passed api_key or default
    active_key = api_key if api_key else OPENROUTER_API_KEY_DEFAULT

    prompt = f"""
You are an expert ATS resume writer.

TASKS:

1. Analyze the Job Description:
   - Extract important keywords
   - Identify required skills
   - Identify tools/technologies
   - Understand responsibilities

2. Analyze the Resume:
   - Missing skills
   - Missing keywords
   - Weak bullet points
   - ATS issues

3. Rewrite and Optimize the Resume:
   - Tailor resume to the job
   - Improve bullet points
   - Add action verbs
   - Add measurable achievements
   - Improve ATS compatibility
   - Keep information truthful

4. Use this structure:

Name:
Summary:
Skills:
Experience:
Projects:
Education:

5. Also provide:
   - ATS Match Score (0-100%)
   - Added Keywords
   - Suggestions for improvement

Candidate Resume:
{resume_text}

Job Description:
{job_description}
"""

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {active_key}",
            "Content-Type": "application/json"
        },
        data=json.dumps({
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        })
    )

    result = response.json()

    return result["choices"][0]["message"]["content"]