# AI Resume Analyzer

An AI-powered Resume Analyzer built using Streamlit that evaluates resumes, calculates ATS scores, detects missing skills, compares resumes with job descriptions, and provides smart improvement suggestions.

## Features

* Upload Resume (PDF/DOCX)
* ATS Score Analysis
* Skill Extraction
* Missing Skills Detection
* Resume vs Job Description Comparison
* AI-based Resume Recommendations
* Resume Optimizer
* Download PDF Report
* Re-analyze Resume Functionality
* Interactive Dashboard UI

## Tech Stack

* Python
* Streamlit
* Google Gemini API
* NLP
* Scikit-learn
* ReportLab
* PDF Processing Libraries

## Project Structure

```bash
resumeanalyser/
│
├── app.py
├── requirements.txt
├── utils/
├── assets/
├── .streamlit/
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/anahublikar/resumeanalyser.git
cd resumeanalyser
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Setup API Key

Create:

```bash
.streamlit/secrets.toml
```

Add:

```toml
GEMINI_API_KEY="your_api_key"
```

## Run the App

```bash
streamlit run app.py
```

## Screenshots

Add your project screenshots here.

## Future Improvements

* Multi-language resume support
* Advanced ATS analysis
* Resume templates
* Job recommendation system
* Cloud deployment

## Deployment

This project can be deployed easily on:

* Streamlit Cloud
* Render
* Railway
* Hugging Face Spaces

## Author

Ana Hublikar

## License

This project is developed for educational and final year project purposes.
