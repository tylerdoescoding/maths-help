import streamlit as st
from io import BytesIO
import database.questions as Qs
import database.users as users
import importlib, time
import main.inject_css as style
import database.notif as notifs

importlib.reload(style)
importlib.reload(Qs)
importlib.reload(users)
importlib.reload(notifs)

style.CSS()

st.dataframe(Qs.UpdateDataframe(), hide_index=True)
admin_id = st.session_state.user_details["user_id"]
target_id = int(st.number_input(label="Pick a Question ID to respond to: ",min_value=0,step=1))
if target_id is not None:
    question_info = Qs.FindQ(target_id)
    if question_info is None:
        st.error("Question ID not in pending responses")
    else:
        title = question_info['title']
        current_state = question_info['Addressed']
        if current_state != 'Pending':
            if not Qs.CheckAssignment(admin_id, target_id):
                st.warning("Someone else already claimed this question.")
            else:
                if current_state == 'Resolved':
                    st.info('This question has been resolved!')

                elif current_state == 'Denied':
                    st.info('This question has been denied.')

                elif current_state == 'Addressed':
                    reply_history = Qs.FindReplies(target_id)
                    if not reply_history:
                        st.info("Still waiting for the student's input...")
                    elif reply_history[-1]["role"] == 'Admin':
                        st.info("Still waiting for the student's input...")
                    else:
                        student_id = question_info["user_id"]
                        answers = Qs.FindFinishedQuestions(student_id)
                        for row in answers:
                            if row["question_id"] == target_id:
                                solution = BytesIO(row['solution'])
                                practice = BytesIO(row['practice_question'])
                                st.subheader(f'Your worked solution')
                                st.image(solution, width=400)
                        
                                st.subheader('Practice Question')
                                st.image(practice, width=400)
                            for msg in reply_history:
                                role = "student" if msg['role'] == "Student" else "tutor"
                                with st.chat_message(role):
                                    st.write(msg['message_text'])
                                    st.caption(f"Sent on {msg['created_at']}")
                            with st.form("reply_admin"):
                                reply = st.text_input("If you want to reply to this response, drop it here:")
                                if st.form_submit_button("Submit reply"):
                                    question_text = f"New reply to your question '{title}'"
                                    notifs.QuestionUserNotif(student_id, question_text)
                                    Qs.ReplyMessage(student_id, target_id, "Admin", reply)
                                    st.success("Successfully sent!")
                                    time.sleep(2)
                                    st.rerun()

                elif current_state == 'In Progress':
                    student_id = question_info["user_id"]
                    question_bytes = BytesIO(question_info['Question_Photo'])
                    st.image(question_bytes, caption="Student's Question", width = 400)
                    st.write({
                        "id": question_info.get("Id") if hasattr(question_info, "get") else question_info["Id"],
                        "keys": list(question_info.keys()) if hasattr(question_info, "keys") else type(question_info).__name__,
                        "attempt_is_none": question_info["Attempt_Photo"] is None,
                        "attempt_type": type(question_info["Attempt_Photo"]).__name__,
                    })
                    if question_info['Attempt_Photo'] is not None:
                        attempt_bytes = BytesIO(question_info['Attempt_Photo'])
                        st.image(attempt_bytes, caption="Student's Attempts", width = 400)
                    else:
                        st.info("The student hasn't uploaded any previous attempts:(")
                    solution = st.file_uploader("Put an image of your worked solution here:",type = ["png","jpg"])
                    feedback = st.text_area("Feedback on Attempts + Mistakes:")
                    question = st.file_uploader("Put a practice question here:",type = ["png","jpg"])
                    submit2 = st.button("Send!", key="AButton4")
                    if submit2:
                        if solution is not None and feedback.strip() is not None and question is not None:
                            st.success("Successfully sent!")
                            student_id = question_info["user_id"]
                            sol_bytes = solution.read()
                            q_bytes = question.read()
                            Qs.Response(target_id,sol_bytes,feedback,q_bytes)
                            Qs.ReplyMessage(student_id, target_id, "Admin", feedback)
                            Qs.Addressed(target_id)
                            question_text = f"New reply to your question '{title}'"
                            notifs.QuestionUserNotif(student_id, question_text)
                            time.sleep(2)
                            st.rerun()
                        else:
                            st.error("All fields are compulsory.")
        else:
            student_id = question_info["user_id"]
            question_bytes = BytesIO(question_info['Question_Photo'])
            attempt_bytes = BytesIO(question_info['Attempt_Photo'])
            st.image(question_bytes, caption="Student's Question", width = 400)
            st.image(attempt_bytes, caption="Student's Attempts", width = 400)
            col1, col2 = st.columns(2)
            with col1:
                accept = st.button("Accept submission", key="AButton3")
                if accept:
                    st.session_state.deny_q = False
                    st.session_state.accept_q = True
                if st.session_state.accept_q:
                    credits = st.radio(label="How many credits would you estimate this question to be worth?", options = (1,2,3,4,5))
                    submit = st.button("Send!",key="AButton4")
                    if submit:
                        if not users.DeductCredits(student_id,credits):
                            st.info("User has insufficient credits! Question denied.")
                            question_text = f"Your question '{title}' was denied for the following reason: Insufficient credits"
                            notifs.QuestionUserNotif(student_id, question_text)
                            Qs.Denied(target_id)
                            time.sleep(2)
                            st.rerun()
                        else:
                            st.success("Successfully sent!")
                            question_text = f"Your question '{title}' has been accepted and is being processed. This question cost {credits} credits. Be patient!"
                            notifs.QuestionUserNotif(student_id, question_text)
                            Qs.Processed(target_id, admin_id, credits)
                            time.sleep(2)
                            st.rerun()

            with col2:
                reject = st.button("Deny submission", key="RejectButton")
                if reject:
                    st.session_state.deny_q = True
                    st.session_state.accept_q = False
                if st.session_state.deny_q:
                    reason = st.text_input("Reason for denial:")
                    submit = st.button("Submit", key="AButton6")
                    if submit:
                        if reason != "":
                            st.info("Question denied.")
                            question_text = f"Your question '{title}' was denied for the following reason: {reason}"
                            notifs.QuestionUserNotif(student_id, question_text)
                            Qs.Denied(target_id)
                            time.sleep(2)
                            st.rerun()
                        else:
                            st.error("You're not allowed to leave this field empty.")

if st.button("Back to Profile", key="AButton1"):
    st.switch_page(st.session_state.pages['admin'])
