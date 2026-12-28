import streamlit as st
from io import BytesIO
import database.questions as Qs
import database.notif as notifs
import main.inject_css as style
import importlib

importlib.reload(style)
importlib.reload(Qs)
importlib.reload(notifs)
style.CSS()

st.title("QUESTION ARCHIVE")
details = st.session_state.user_details
st.dataframe(Qs.StudentDataframe(details["user_id"]))
titles = Qs.StudentDataframe(details["user_id"])['Question Title']

input_title = st.selectbox("Select a question title you want to look up:", titles)
if Qs.FindQFromTitle(input_title) is None:
    st.info("This is not the title of any question you've submitted or finished.")
else:
    target_id = Qs.FindQFromTitle(input_title)['question_id']
    details = Qs.FindQ(target_id)
    question_bytes = BytesIO(details['Question_Photo'])
    st.image(question_bytes, caption="Your Question", width = 400)
    if details['Attempt_Photo'] is not None:
        attempt_bytes = BytesIO(details['Attempt_Photo'])
        st.image(attempt_bytes, caption="Your Attempts", width = 400)
    else:
        st.info("You didn't upload any previous attempts.")
    status = details['Addressed']
    if status == "Denied":
        st.info("This question was denied.")
    elif status == "Resolved":
        answer = Qs.FindAns(target_id)
        answer_bytes = BytesIO(answer['solution'])
        practice_bytes = BytesIO(answer['practice_question'])
        st.image(answer_bytes, caption="Tutor's Solution", width = 400)
        st.image(practice_bytes, caption="Tutor's Practice Question", width = 400)
        st.subheader("Reply History")
        reply_history = Qs.FindReplies(target_id)
        for msg in reply_history:
            role = "student" if msg['role'] == "Student" else "tutor"
            with st.chat_message(role):
                st.write(msg['message_text'])
                st.caption(f"Sent on {msg['created_at']}")
    elif status == "In Progress" or status == "Addressed":
        st.info("This question is still being processed by our tutors! Go to the Addressed Submissions page.")
    else:
        st.info("Our tutors have not processed this question yet. Come back later!")

if st.button("Back to Profile", key="AButton1"):
    st.switch_page(st.session_state.pages['student'])