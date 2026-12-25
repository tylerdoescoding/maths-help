import streamlit as st
import time, importlib
from datetime import date
import database.sub as sub
import database.notif as notifs

importlib.reload(sub)
importlib.reload(notifs)

details = st.session_state.user_details
st.header('Confirm your payment')
if st.button("Back To Profile",key="AButton1"):
    st.session_state.confirm_purchase = False
    st.switch_page(st.session_state.pages['student'])
choice = st.radio(label="Are you from Malaysia?", options=("Yes","No"), index = None)
months = st.number_input(
label= "How many months would you like your subscription for?",
min_value = 0,
step = 1
)
if choice == "Yes":
    with st.form("If you're Malaysian:"):
        st.write("<insert picture here>")
        st.write("Please pay to my TNG!")
        question = st.file_uploader("Upload payment evidence here:", type = ["png","jpg"])
        submit = st.form_submit_button("Done Paying!")
        if submit:
            if question is None:
                st.error("Must have payment evidence!")
            else:
                st.success("Successfully received!")
                time.sleep(3) 
                text = f"You received payment evidence from user ID {details['user_id']} ({details['Username']})."
                notifs.SubscriptionAdminNotif(text)
                sub.SubscriptionData(details['user_id'], months, question)
                st.session_state.confirm_purchase = False
                st.switch_page(st.session_state.pages['student'])
elif choice == "No":
    with st.form("Otherwise:"):
        st.write("<insert picture here>")
        st.write("Please pay here")
        question = st.file_uploader("Upload payment evidence here:", type = ["png","jpg"])
        submit = st.form_submit_button("Done Paying!")
        if submit:
            if question is None:
                st.error("Must have payment evidence!")
            else:
                st.success("Successfully received!")
                time.sleep(3)
                sub.SubscriptionData(details['user_id'], months, question)
                st.session_state.confirm_purchase = False
                st.switch_page(st.session_state.pages['student'])


