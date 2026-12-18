import streamlit as st
import time, importlib
import database.questions as Qs
import main.inject_css as style

importlib.reload(Qs)
importlib.reload(style)

style.CSS()

with st.form("add_topic"):
    topic = st.text_input("Type the topic you want to add:")
    grade = st.radio("Which grade is this?", options = (7,8,9,10,11))
    submit = st.form_submit_button("Add Topic", key="AButton1")

if submit:
    if topic.strip() is not None:
        st.success("Successfully added!")
        Qs.InsertTopic(topic, grade)
        time.sleep(2)
        st.switch_page(st.session_state.pages['admin'])
    else:
        st.error("Must input a topic name!")

if st.button("Back to Profile", key="AButton2"):
    st.switch_page(st.session_state.pages['admin'])