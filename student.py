import streamlit as st
import pickle
import pandas as pd

# Load trained model
with open("student_placement_model.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(
    page_title="Student Skill Gap Analyzer",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Skill Gap Analyzer")
st.subheader("Decision Tree Based Placement Readiness System")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    cgpa = st.number_input("CGPA", 0.0, 10.0, 8.0)
    internships = st.number_input("Internships Count", 0, 20, 1)
    projects = st.number_input("Projects Count", 0, 20, 2)
    certifications = st.number_input("Certifications Count", 0, 20, 1)
    coding = st.slider("Coding Skill Score", 0, 100, 70)
    aptitude = st.slider("Aptitude Score", 0, 100, 70)
    communication = st.slider("Communication Skill Score", 0, 100, 70)

with col2:
    logical = st.slider("Logical Reasoning Score", 0, 100, 70)
    hackathons = st.number_input("Hackathons Participated", 0, 20, 0)
    github = st.number_input("GitHub Repositories", 0, 50, 1)
    mock = st.slider("Mock Interview Score", 0, 100, 70)
    attendance = st.slider("Attendance Percentage", 0, 100, 85)
    backlogs = st.number_input("Backlogs", 0, 20, 0)
    leadership = st.slider("Leadership Score", 0, 100, 70)
    study = st.number_input("Study Hours Per Day", 0, 24, 4)

st.markdown("---")

if st.button("Analyze Student"):

    # Input for ML model
    data = pd.DataFrame([[
        cgpa,
        internships,
        projects,
        certifications,
        coding,
        aptitude,
        communication,
        logical,
        hackathons,
        github,
        mock,
        attendance,
        backlogs,
        leadership,
        study
    ]], columns=[
        'cgpa',
        'internships_count',
        'projects_count',
        'certifications_count',
        'coding_skill_score',
        'aptitude_score',
        'communication_skill_score',
        'logical_reasoning_score',
        'hackathons_participated',
        'github_repos',
        'mock_interview_score',
        'attendance_percentage',
        'backlogs',
        'leadership_score',
        'study_hours_per_day'
    ])

    # Decision Tree Prediction
    prediction = model.predict(data)

    # Readiness Score
    readiness_score = (
        coding +
        aptitude +
        communication +
        logical +
        mock +
        leadership
    ) / 6

    st.subheader("📊 Result")

    st.metric(
        "Placement Readiness Score",
        f"{readiness_score:.1f}%"
    )

    # Final Decision
    if (
        cgpa >= 7.0 and
        coding >= 60 and
        aptitude >= 60 and
        communication >= 60 and
        logical >= 60 and
        backlogs == 0
    ):
        st.success("✅ Placement Ready")
    else:
        st.error("❌ Needs Improvement")

    st.markdown("---")

    st.subheader("📌 Skill Gap Analysis")

    gaps = []

    if cgpa < 7:
        gaps.append("Improve CGPA")

    if coding < 70:
        gaps.append("Improve Coding Skills")

    if aptitude < 70:
        gaps.append("Improve Aptitude")

    if communication < 70:
        gaps.append("Improve Communication Skills")

    if logical < 70:
        gaps.append("Improve Logical Reasoning")

    if internships < 1:
        gaps.append("Complete an Internship")

    if projects < 2:
        gaps.append("Build More Projects")

    if certifications < 2:
        gaps.append("Earn More Certifications")

    if github < 3:
        gaps.append("Improve GitHub Portfolio")

    if attendance < 75:
        gaps.append("Improve Attendance")

    if backlogs > 0:
        gaps.append("Clear Academic Backlogs")

    if len(gaps) == 0:
        st.success("🎉 No Major Skill Gaps Found")
    else:
        for gap in gaps:
            st.warning("⚠ " + gap)

    st.markdown("---")

    st.subheader("📈 Student Summary")

    summary = pd.DataFrame({
        "Parameter": [
            "CGPA",
            "Coding",
            "Aptitude",
            "Communication",
            "Logical",
            "Mock Interview",
            "Leadership"
        ],
        "Score": [
            cgpa * 10,
            coding,
            aptitude,
            communication,
            logical,
            mock,
            leadership
        ]
    })

    st.dataframe(summary, use_container_width=True)

    st.write("Decision Tree Prediction Value:", prediction[0])

st.markdown("---")
st.caption("Student Skill Gap Analyzer using Decision Tree Machine Learning")