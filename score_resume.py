import json

# Load parsed resume metadata
with open("metadata.json", "r") as f:
    resumes = json.load(f)

# User input
target_role = input("Enter the job title you are recruiting for (e.g., Data Analyst): ").strip()
target_skills_input = input("Enter the required skills (comma-separated): ").strip()
num_top = int(input("Enter how many top candidates you want (e.g., 3 or 5): ").strip())

# Convert skills input into a list
target_skills = [skill.strip().lower() for skill in target_skills_input.split(",")]

# Scoring function
def score_resume(resume):
    score = 0
    if target_role.lower() in resume.get("designation", "").lower():
        score += 30
    years = resume.get("years_of_experience", 0)
    score += min(years * 5, 25)
    resume_skills = [s.lower() for s in resume.get("skills", [])]
    matched_skills = [s for s in resume_skills if s in target_skills]
    score += len(matched_skills) * 5
    return min(score, 100)

# Score all resumes
for resume in resumes:
    resume["score"] = score_resume(resume)

# Sort by score and select top N
top_resumes = sorted(resumes, key=lambda x: x["score"], reverse=True)[:num_top]

# Save to JSON file
with open("scored_resumes.json", "w") as f:
    json.dump(top_resumes, f, indent=4)

# Print results
print(f"\nTop {num_top} Candidates Based on Your Criteria:\n")
for r in top_resumes:
    print(f"{r['name']} – {r['designation']} – Score: {r['score']}")
