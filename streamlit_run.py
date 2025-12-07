import streamlit as st
from docx import Document
from pdfminer.high_level import extract_text as extract_pdf_text
import re
import json
import os
from datetime import datetime

# Parse .docx file
def extract_text_from_docx(file):
    doc = Document(file)
    return [para.text.strip() for para in doc.paragraphs if para.text.strip()]

# Parse .pdf file
def extract_text_from_pdf(file):
    text = extract_pdf_text(file)
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines

# Clean line
def clean_line(line):
    line = re.sub(r'[^\w\s@.+\-:/]', '', line)
    return re.sub(r'\s+', ' ', line).strip()


def extract_metadata(lines):
    metadata = {
        "name": lines[0] if lines else "Unknown",
        "email": "",
        "phone": "",
        "designation": "",
        "years_of_experience": 0,
        "skills": []
    }

    for i, line in enumerate(lines):
        lower_line = line.lower()

        # Email
        if "email" in lower_line or re.search(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", line):
            email_match = re.search(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", line)
            if email_match and not metadata["email"]:
                metadata["email"] = email_match.group()

        # Phone
        if "phone" in lower_line or re.search(r"\+?\d[\d\s-]{8,15}", line):
            phone_match = re.search(r"\+?\d[\d\s-]{8,15}", line)
            if phone_match and not metadata["phone"]:
                metadata["phone"] = phone_match.group().replace(" ", "")

        # Designation: "Designation: Role"
        if "designation" in lower_line and ":" in line:
            parts = line.split(":")
            if len(parts) == 2:
                metadata["designation"] = parts[1].strip().title()

        # Designation: "Role at Company"
        if " at " in lower_line and not metadata["designation"]:
            parts = line.split(" at ")
            if len(parts) == 2 and len(parts[0].split()) <= 6:
                metadata["designation"] = parts[0].strip().title()

        # Designation from experience lines if not found yet
        if "experience" in lower_line and not metadata["designation"]:
            for j in range(i + 1, min(i + 5, len(lines))):
                if " at " in lines[j].lower():
                    metadata["designation"] = lines[j].split(" at ")[0].strip().title()
                    break

        # Experience
        if "experience" in lower_line or "duration" in lower_line or "summary" in lower_line:
            year_match = re.search(r"(\d{1,2})\+?\s+year", lower_line)
            if year_match:
                metadata["years_of_experience"] = max(metadata["years_of_experience"], int(year_match.group(1)))

    # Skills
    for i, line in enumerate(lines):
        if "skills" in line.lower():
            skills = []
            for j in range(i + 1, len(lines)):
                next_line = lines[j].strip()
                if next_line.startswith("-") or next_line.startswith("•"):
                    skills.append(next_line.lstrip("-•").strip())
                elif next_line == "":
                    continue
                else:
                    break
            metadata["skills"] = skills
            break

    return metadata

#streamlit run

st.set_page_config(page_title="Universal Resume Parser", layout="centered")
st.title("Resume Metadata Extractor (.docx & .pdf)")

uploaded_file = st.file_uploader("Upload a Resume", type=["docx", "pdf"])

if uploaded_file is not None:
    st.success("File uploaded!")

    # Detect file type
    file_type = uploaded_file.name.lower().split(".")[-1]
    
    if file_type == "docx":
        raw_lines = extract_text_from_docx(uploaded_file)
    elif file_type == "pdf":
        raw_lines = extract_text_from_pdf(uploaded_file)
    else:
        st.error("Unsupported file format.")
        st.stop()

    # Clean and extract
    lines = [clean_line(line.lower()) for line in raw_lines if line.strip()]
    metadata = extract_metadata(lines)

    # Display metadata
    st.subheader("Extracted Metadata")
    st.json(metadata)

    # Save JSON
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"resume_metadata_{timestamp}.json"
    with open(filename, "w") as f:
        json.dump(metadata, f, indent=4)

    st.success(f"Metadata saved as `{filename}`")
