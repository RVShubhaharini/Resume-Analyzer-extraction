import json
from collections import Counter

# Load metadata.json (make sure the path is correct)
with open("metadata.json", "r") as f:
    results = json.load(f)

def generate_stats(metadata_list):
    total = len(metadata_list)
    designations = [m["designation"] for m in metadata_list if m.get("designation")]
    experience_years = [m["years_of_experience"] for m in metadata_list if m.get("years_of_experience", 0) > 0]
    all_skills = [skill for m in metadata_list for skill in m.get("skills", [])]

    stats = {
        "total_resumes": total,
        "unique_designations": len(set(designations)),
        "average_experience": round(sum(experience_years) / len(experience_years), 2) if experience_years else 0,
        "top_skills": Counter(all_skills).most_common(5)
    }

    return stats

# Generate and print stats
stats = generate_stats(results)

print("\n Summary:")
print(f"- Total resumes processed: {stats['total_resumes']}")
print(f"- Unique designations found: {stats['unique_designations']}")
print(f"- Average years of experience: {stats['average_experience']} years")
print("- Top skills:")
for skill, count in stats["top_skills"]:
    print(f"  - {skill}: {count}")
