import streamlit as st
from io import BytesIO
import database.questions as Qs
import database.notif as notifs
import time
import main.inject_css as style
import importlib

importlib.reload(style)
importlib.reload(Qs)
importlib.reload(notifs)
style.CSS()

st.title("QUESTIONS IN PROGRESS")
details = st.session_state.user_details
st.dataframe(Qs.StudentDataframe(details["user_id"]))
answers = Qs.FindFinishedQuestions(details["user_id"])
if not answers:
    st.info("Sorry, you don't have any addressed questions yet.")
else:
    for row in answers:
        q_id = row['question_id']
        Question = Qs.FindQ(q_id)
        title = Question['title']
        with st.expander(f"Solution to Question: {title}"):
            solution = BytesIO(row['solution'])
            practice = BytesIO(row['practice_question'])
            st.subheader('Worked solution')
            st.image(solution, width=500)

            st.subheader('Practice Question')
            st.image(practice, caption="Try this question to test your understanding!", width=500)

            reply_history = Qs.FindReplies(q_id)
            if not reply_history:
                with st.form(f"reply {q_id}"):
                    reply = st.text_input("If you want to reply to this response, drop it here:")
                    if st.form_submit_button("Submit reply"):
                        Qs.ReplyMessage(details["user_id"], q_id, "Student", reply)
                        question_text = f"New reply to '{title}' from user ID {details['user_id']}"
                        notifs.QuestionAdminNotif(question_text)
                        st.success("Successfully sent!")
                        time.sleep(2)
                        st.rerun()
            else:
                st.subheader("Message history")
                for msg in reply_history:
                    role = "student" if msg['role'] == "Student" else "tutor"
                    with st.chat_message(role):
                        st.write(msg['message_text'])
                        st.caption(f"Sent on {msg['created_at']}")
                if reply_history[-1]["role"] == "Admin":
                    with st.form(f"reply {q_id}"):
                        reply = st.text_input("If you want to reply to this response, drop it here:")
                        if st.form_submit_button("Submit reply"):
                            if reply is not None:
                                Qs.ReplyMessage(details["user_id"], q_id, "Student", reply)
                                question_text = f"New reply to '{title}' from user ID {details['user_id']}"
                                notifs.QuestionAdminNotif(question_text)
                                st.success("Successfully sent!")
                                time.sleep(2)
                                st.rerun()
                            else:
                                st.warning("Need to enter message before submitting!")
                else:
                    st.info("Still waiting for your tutor's response...")

            if st.button("Mark as Resolved"):
                Qs.Resolved(q_id)
                st.success("Question marked as resolved!")
                time.sleep(2)
                st.rerun()

if st.button("Back to Profile", key="AButton1"):
    st.switch_page(st.session_state.pages['student'])