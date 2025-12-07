# Resume Text Extraction & Metadata Builder

# Objective

To extract clean and structured metadata (name, email, phone, designation, skills, experience) from `.docx` resumes and output them in a machine-readable format like JSON.


# Tools Used

- **Language**: Python 3
- **Libraries**:
  - [`python-docx`](https://python-docx.readthedocs.io/en/latest/) – to extract text from `.docx` resumes
    (all resumes where in docx format only so i used this)
  - `re` – for regular expression based pattern matching
  - `json` – to store structured metadata
  - `os` – for handling file paths and directories


# Functionality

- Extract text from `.docx` resumes
- Preprocess text:
  - Convert to lowercase
  - Remove special characters and extra whitespace
  - Separate the text into logical sections: Name, Email, Phone, Skills, Experience, Education.
  - Fields like linkedIn url , personal details are left out as majority of the resumes do not have those details.
  - Parse important fields:
  - **Name**
  - **Email**
  - **Phone**
  - **Designation**
  - **Years of Experience**
  - **Skills**
- Store results in `metadata.json`


# Statistics Summary

- **Total Resumes Processed**: 10
- **Unique Designations Found**: 6
- **Average Years of Experience**: 3.2 years
- **Most Common Skills**:
  - Python (4)
  - Django (2)
  - Power bi (2)
  - SQL (2)
  - Statistics (2)


# Insights & Improvements

- **Skill Gaps Detected**: Several candidates listed strong backend skills but lacked DevOps tools like Jenkins or Docker.
- **Standardization Suggestion**: A common resume template could improve parsing reliability and consistency.
- **Accuracy Boost**: Adding Named Entity Recognition (NER) or using an NLP model like spaCy or BERT could improve        designation and skill extraction.

# Challenges Faced

- **Inconsistent formatting** across resumes:
  - Some resumes had fields like `Designation:` explicitly mentioned.
  - Others had it buried in the `Experience` section as `Job Title at Company`.
- **Email and phone numbers** were sometimes under sections like `Personal Details`, making simple line-by-line checks insufficient.
- **Skill extraction** required checking for bullet points after the `Skills` section.
- **Other fields** where left out like LinkedIn url , other personal informations and the company they worked previously 
  as it wasnt mentioned to be added to the metadata and only few resumes held those out of all.
- **Experience parsing** was ambiguous in some resumes (e.g., "Worked since 2020" instead of "2 years").


# Patterns Used for Parsing

| Field              | Pattern/Logic Used |
|-------------------|--------------------|
| **Name**           | First non-empty line assumed to be the candidate’s name |
| **Email**          | Regex: `[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+` |
| **Phone**          | Regex: `\+?\d[\d\s-]{8,15}` |
| **Designation**    | - `Designation: <title>`<br>- `<title> at <company>`<br>- Matching known titles from a predefined list |
| **Experience**     | Regex: `(\d{1,2})\+?\s+year` |
| **Skills**         | Collected from bullet points (`-` or `•`) under a `Skills` section |

# Output
json
{
  "file": "Resume_1_DevOps_Engineer.docx",
  "name": "Ashok",
  "email": "candidate1@example.com",
  "phone": "+91-900001000",
  "designation": "Devops Engineer",
  "years_of_experience": 1,
  "skills": ["AWS", "Kubernetes", "CI/CD", "Docker"]
}

--------------------------------------------------------------------
## More Implementations (Extra)

## 1.Streamlit Resume Analyzer

To enhance usability and accessibility, a Streamlit-based web interface was developed.

# Features:
- Upload resumes in `.docx` or `.pdf` format.
- To parse all the uploaded resumes and save it as a json file for easy reading of the resumes based on what is necessary for us alone

# Output 

 - As a json file containing name,email,phone,designation,experience and skills

## 2.Resume Scoring System

To assist in shortlisting the most relevant candidates, an automatic scoring system was implemented.

# Scoring Criteria:
| Criteria               | Points              |
|------------------------|---------------------|
| Matching Designation   | +10 points          |
| Years of Experience    | +5 points per year (max 50) |
| Skill Match            | +5 points per skill |

# How It Works:
1. You enter:
   - The job role you're hiring for (e.g., "Data Analyst")
   - A comma-separated list of required skills (e.g., `Python, SQL, Tableau`)
   - The number of top candidates to select (e.g., Top 3)
2. The script scores each resume based on how well it matches the role and skills.
3. The top N candidates are selected and saved to `scored_resumes.json`.

# Output

  - A json based file having the metadata of the shortlisted resumes

## 3.Resume Insights Dashboard (Streamlit)

To gain meaningful inferences from parsed resumes, an interactive dashboard was created using Streamlit and Plotly. This dashboard helps HRs or recruiters visualize, filter, and understand the talent pool based on real-time uploaded resumes.  

# Visual Analytics

# 1.Top 10 Most Common Skills
A bar chart displaying the most frequently listed skills in the uploaded resumes.

# 2.Experience vs Skill Count
A scatter plot showing if highly experienced candidates also list more skills.

# 3.Experience Buckets
Histogram grouping candidates into:
  - 0–1 years
  - 1–3 years
  - 3–5 years
   - 5+ years

# Technologies Used

  - Streamlit for interactive UI
  - Plotly for visualizations
  - Pandas for data manipulation
  - Python backend for parsing logic
'''

