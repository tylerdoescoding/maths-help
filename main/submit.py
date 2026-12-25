import streamlit as st
import pandas as pd
import time, importlib
import database.questions as Qs

importlib.reload(Qs)

details = st.session_state.user_details
layer_1 = ["Y9 Mathematics", "GCSE Statistics", "0580 Mathematics", "0606 Additional Mathematics", "9709 Pure", "9709 Applied", "9231 Further Pure", "9231 Further Applied"]
layer_2 = {"Y9 Mathematics": ["Number", "Algebra", "Geometry", "Probability and Statistics", "Other"],
           "GCSE Statistics": ["Data Representation", "Correlation", "Binomial Distribution", "Probability", "Other"],
           "0580 Mathematics": ["Number", "Algebra", "Geometry", "Trigonometry", "Probability and Statistics", "Other"],
           "0606 Additional Mathematics": ["Algebra", "Geometry", "Trigonometry", "Calculus", "Permutations and Combinations", "Other"],
           "9709 Pure": ["P1 Algebra", "P3 Algebra", "Geometry", "Trigonometry", "P1 Calculus", "P3 Calculus", "Complex Numbers", "Other"],
           "9709 Applied": ["Mechs: SUVAT", "Mechs: Systems and Equilibrium", "Mechs: Calculus", "Stats: Data Representation", "Stats: Probability", "Stats: Discrete Random Variables and Probability Distributions", "Stats: Permutations and Combinations", "Other"],
           "9231 Further Pure": ["FP1 Algebra", "FP2 Algebra", "FP1 Matrices", "FP2 Matrices", "Polar Coordinates and Coordinate Geometry", "Calculus", "Complex Numbers", "Other"],
           "9231 Further Applied": ["FMechs: Projectiles", "FMechs: Equilibrium", "FMechs: Hooke's Law", "FMechs: Circular Motion", "FMechs: Momentum", "FMechs: Calculus", "FStats: Continuous Random Variables", "FStats: t-tests", "FStats: chi-squared tests", "FStats: Non-parametric tests", "FStats: Probability generating functions", "Other"]
}

st.header("Submission Form")
deadline = st.date_input("Enter the deadline for submission:")
question = st.file_uploader("Upload your question file:", type = ["png","jpg","pdf"])
attempts = st.file_uploader("Upload your previous attempts:", type = ["png","jpg","pdf"])
title = st.text_input("Give this question an informative title:")

paper = st.selectbox("Paper/Grade", layer_1)
topic = st.selectbox("Topic", layer_2[paper])
note = ""
if topic == "Other":
    note = st.text_input("Add a topic note: (optional)")
submit = st.button("Submit")
if submit:
    if question is None or attempts is None or topic is None:
        st.error("Question file, attempts file, and topic are all compulsory.")
    elif title.strip() == "":
        st.error("Please give a title.")
    else:
        st.success("Your submission has been received. Thank you!")
        selected_topic_id = Qs.GetTopicId(paper, topic)
        Qs.InsertQuestion(selected_topic_id, details['user_id'],deadline,question,attempts,title,note)
        time.sleep(2)
        st.switch_page(st.session_state.pages['student'])

if st.button("Back to Profile"):
    st.switch_page(st.session_state.pages['student'])
    