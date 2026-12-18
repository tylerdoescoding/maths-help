import streamlit as st
import pandas as pd
import time, importlib
import database.questions as Qs

importlib.reload(Qs)

details = st.session_state.user_details

st.header("Submission Form")
with st.form("submission_form"):
    grade = st.selectbox("Select your grade:", ["9", "10", "11", "12", "13"])
    deadline = st.date_input("Enter the deadline for submission:")
    question = st.file_uploader("Upload your question file:", type = ["png","jpg","pdf"])
    attempts = st.file_uploader("Upload your previous attempts:", type = ["png","jpg","pdf"])
    title = st.text_input("Give this question an informative title:")
    submit = st.form_submit_button("Submit")
if submit:
    if question is None:
        st.error("Please put a question file.")
    elif attempts is None:
        st.error("Please put your previous attempts.")
    elif title.strip() == "":
        st.error("Please give a title.")
    else:
        st.success("Your submission has been received. Thank you!")
        Qs.InsertQuestion(details['user_id'],deadline,question,attempts,title)
        time.sleep(2)
        st.switch_page(st.session_state.pages['student'])

if st.button("Back to Profile"):
    st.switch_page(st.session_state.pages['student'])
    