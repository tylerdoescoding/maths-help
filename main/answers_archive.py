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

st.title("SOLUTION ARCHIVE")
st.dataframe(Qs.UpdateArchivedDataframe())
target_id = st.number_input("Select a question ID to search for:", step=1)
if Qs.FindQ(target_id) is None:
    st.info("This is not the ID of any question you've processed.")
else:
    details = Qs.FindQ(target_id)
    question_bytes = BytesIO(details['Question_Photo'])
    st.image(question_bytes, caption="Student's Question", width = 400)
    if details['Attempt_Photo'] is not None:
        attempt_bytes = BytesIO(details['Attempt_Photo'])
        st.image(attempt_bytes, caption="Student's Attempts", width = 400)
    else:
        st.info("The student didn't upload any previous attempts.")
    status = details['Addressed']
    if status == "Denied":
        st.info("You denied this question.")
    elif status == "Resolved":
        answer = Qs.FindAns(target_id)
        answer_bytes = BytesIO(answer['solution'])
        practice_bytes = BytesIO(answer['practice_question'])
        st.image(answer_bytes, caption="Your Solution", width = 400)
        st.image(practice_bytes, caption="Your Practice Question", width = 400)
        st.subheader("Reply History")
        reply_history = Qs.FindReplies(target_id)
        for msg in reply_history:
            role = "student" if msg['role'] == "Student" else "tutor"
            with st.chat_message(role):
                st.write(msg['message_text'])
                st.caption(f"Sent on {msg['created_at']}")
    elif status == "In Progress" or status == "Addressed":
        st.info("You are still answering/replying to this question! Go to the View Submissions page.")
    else:
        st.info("Go answer this question; it hasn't been processed!")

if st.button("Back to Profile", key="AButton1"):
    st.switch_page(st.session_state.pages['admin'])