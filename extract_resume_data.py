import os
import re
import json
from docx import Document

# Folder where resumes are stored
RESUME_FOLDER = os.path.expanduser("~/Downloads/Resume_Analyzer/resumes")
OUTPUT_FILE = "metadata.json"

def clean_line(line):
    line = re.sub(r'[^\w\s@.+\-:/]', '', line)  # Keep only useful symbols
    return re.sub(r'\s+', ' ', line).strip()

def extract_text_from_docx(path):
    doc = Document(path)
    return [para.text.strip() for para in doc.paragraphs if para.text.strip()]

def extract_metadata(lines):
    metadata = {
        "file": "",
        "name": lines[0] if lines else "Unknown",
        "email": "",
        "phone": "",
        "designation": "",
        "years_of_experience": 0,
        "skills": []
    }

    # Define known designations for fallback
    known_roles = [
        "data analyst", "software engineer", "devops engineer", "frontend developer", "backend developer",
        "data scientist", "project manager", "full stack developer", "business analyst", "ml engineer"
    ]

    for i, line in enumerate(lines):
        lower_line = line.lower().strip()

        # EMAIL Extraction
        if "email" in lower_line or re.search(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", line):
            email_match = re.search(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", line)
            if email_match and not metadata["email"]:
                metadata["email"] = email_match.group()

        # PHONE Extraction
        if "phone" in lower_line or re.search(r"\+?\d[\d\s-]{8,15}", line):
            phone_match = re.search(r"\+?\d[\d\s-]{8,15}", line)
            if phone_match and not metadata["phone"]:
                metadata["phone"] = phone_match.group().replace(" ", "")

        # DESIGNATION Extraction from "Designation: XYZ"
        if "designation" in lower_line and ":" in line:
            parts = line.split(":")
            if len(parts) == 2:
                metadata["designation"] = parts[1].strip().title()

        # DESIGNATION from "XYZ at Company"
        if " at " in lower_line and not metadata["designation"]:
            parts = line.split(" at ")
            if len(parts) == 2 and len(parts[0].split()) <= 6:
                metadata["designation"] = parts[0].strip().title()

        # DESIGNATION from known roles in free text
        if not metadata["designation"]:
            for role in known_roles:
                if role in lower_line:
                    metadata["designation"] = role.title()
                    break

        # EXPERIENCE
        if "experience" in lower_line or "duration" in lower_line or "summary" in lower_line:
            year_match = re.search(r"(\d{1,2})\+?\s+year", lower_line)
            if year_match:
                metadata["years_of_experience"] = max(metadata["years_of_experience"], int(year_match.group(1)))

    # SKILLS extraction from "Skills" section
    for i, line in enumerate(lines):
        if "skills" in line.lower():
            skills = []
            for j in range(i+1, len(lines)):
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

def main():
    results = []
    for file in os.listdir(RESUME_FOLDER):
        if file.endswith(".docx"):
            file_path = os.path.join(RESUME_FOLDER, file)
            print(f"Processing {file}")
            # Step 1: Extract raw lines
            raw_lines = extract_text_from_docx(file_path)

            # Step 2: Clean lines
            lines = [clean_line(line.lower()) for line in raw_lines if line.strip()]

            meta = extract_metadata(lines)
            meta["file"] = file
            results.append(meta)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(results, f, indent=4)
    
    print(f"\n Extraction complete. Output saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()