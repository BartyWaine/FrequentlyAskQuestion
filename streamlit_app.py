import streamlit as st

st.title("Inversion Brainstorming Tool")

st.write("Select a negative cause to get the related solution.")

solutions_map = {
    "Financial stress": "Expand scholarships and financial aid programs",
    "Lack of emotional support": "Create mentorship and counseling programs",
    "Overly difficult or boring classes": "Offer engaging and flexible courses",
    "Poor teaching quality": "Provide teacher training and student feedback systems",
    "Feeling of isolation": "Organize community-building and club activities",
    "No clear career path": "Offer career guidance and internship opportunities",
    "Lack of motivation": "Implement motivational workshops and goal-setting programs",
    "Time management issues": "Provide time management training and study skills courses",
    "Academic pressure": "Introduce stress management and wellness programs",
    "Poor study habits": "Offer academic tutoring and study group formations",
    "Mental health issues": "Establish mental health services and support groups",
    "Lack of social integration": "Create orientation programs and social events",
    "Inadequate academic support": "Enhance advising and academic resources"
}

negative_cause = st.selectbox("Select Negative Cause:", list(solutions_map.keys()))

if negative_cause:
    if negative_cause in solutions_map:
        st.success(f"Related Solution: {solutions_map[negative_cause]}")
    else:
        st.error("No mapped solution found for this negative cause.")
