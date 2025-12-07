import streamlit as st
import json
import pandas as pd
import plotly.express as px
from collections import Counter

# Load metadata
with open("metadata.json", "r") as f:
    data = json.load(f)

df = pd.DataFrame(data)

st.set_page_config(page_title="Resume Insights Dashboard", layout="wide")
st.title("Resume Insights Dashboard")

# Skill-Based Filtering

all_skills = set(skill for row in df["skills"] for skill in row)
selected_skill = st.selectbox("Select a Skill to Filter Candidates", sorted(all_skills))

filtered_df = df[df["skills"].apply(lambda skills: selected_skill.lower() in [s.lower() for s in skills])]

st.markdown(f"# Candidates Skilled in **{selected_skill}**")
st.dataframe(filtered_df[["name", "designation", "email", "years_of_experience"]])

# Top 10 most common skills

# Flatten skills list and count frequencies
flat_skills = [skill.lower() for skills in df["skills"] for skill in skills]
skill_counts = Counter(flat_skills)
top_skills = pd.DataFrame(skill_counts.most_common(10), columns=["Skill", "Count"])

st.markdown("###  Top 10 Most Common Skills")
fig4 = px.bar(top_skills, x="Skill", y="Count", title="Most Frequently Occurring Skills")
st.plotly_chart(fig4, use_container_width=True)


# Experience-Based Chart

st.markdown("# Top Experienced Candidates")
top_exp = df.sort_values(by="years_of_experience", ascending=False).head(5)

fig2 = px.bar(top_exp, x="name", y="years_of_experience", color="designation", title="Top 5 Most Experienced Candidates")
st.plotly_chart(fig2, use_container_width=True)

# Designation Frequency

st.markdown("# Designation Distribution")
fig3 = px.pie(df, names="designation", title="Distribution of Designations")
st.plotly_chart(fig3, use_container_width=True)

#Experience vs Skill Count Scatter Plot

df["num_skills"] = df["skills"].apply(len)

st.markdown("# Experience vs Number of Skills")
fig5 = px.scatter(df, x="years_of_experience", y="num_skills", color="designation",
                  hover_data=["name"], title="Correlation Between Experience and Number of Skills")
st.plotly_chart(fig5, use_container_width=True)

#Experience Buckets Histogram

def bucket_experience(yrs):
    if yrs < 1:
        return "0–1 yrs"
    elif yrs <= 3:
        return "1–3 yrs"
    elif yrs <= 5:
        return "3–5 yrs"
    else:
        return "5+ yrs"

df["exp_bucket"] = df["years_of_experience"].apply(bucket_experience)

st.markdown("###  Candidates per Experience Bucket")
fig6 = px.histogram(df, x="exp_bucket", color="designation", title="Experience Group Distribution")
st.plotly_chart(fig6, use_container_width=True)

