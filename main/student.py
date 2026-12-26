import streamlit as st
import pandas as pd
import database.sub as sub
import database.users as users
import database.questions as Qs
import database.notif as notifs
import main.inject_css as style
import importlib, time

importlib.reload(sub)
importlib.reload(users)
importlib.reload(Qs)
importlib.reload(style)
importlib.reload(notifs)

details = st.session_state.user_details
current_user_id = details['user_id']

true_details = users.FindId(current_user_id)
st.session_state.user_details = true_details
subscription_expire = sub.FetchExpirationDate(details['user_id'])

if sub.ExpireSubscriptions(current_user_id) > 0:
    expire_text = f"Sorry {true_details['Username']}, your subscription got expired:("
    users.DeactivateSubscription(current_user_id, expire_text)
                         
style.CSS()

st.title(f"Welcome, {true_details['Username']}!")
if not notifs.FetchUnreadNotifs(current_user_id):
    with st.popover("🔔", use_container_width=False):
        st.success('All caught up! No unread notifications.')
else:
    all = notifs.FetchUnreadNotifs(current_user_id)
    st.info(f"{len(all)} unread notification(s)")
    with st.popover("🔔❗️", use_container_width=False):
        subs = notifs.FetchSubscriptionNotifs(current_user_id)
        Questions = notifs.FetchQuestionNotifs(current_user_id)
        st.subheader('Subscriptions')
        for notification in subs:
            st.write(notification['notif_text'])
            st.caption(notification['created_at'])
        st.subheader('Unresolved Questions')
        for notification in Questions:
            st.write(notification['notif_text'])
            st.caption(notification['created_at'])
        if st.button("Mark All Notifs As Read", key="AButton7"):
            st.success('Successfully read!')
            time.sleep(2)
            notifs.MarkRead(current_user_id)
            st.rerun()

col1, col2 = st.columns(2)

with col1:
    with st.container():
        st.metric(label="Credits Remaining",
        value=true_details['Credits'],
        help="A question might cost anywhere from 1 to 5 credits depending on complexity.",
        )

with col2:
    with st.container():
        if true_details['Credits'] != 0:
            st.metric(label="Date of Subscription/Credits Expiration",
            value=subscription_expire)
        else:
            st.metric(label="Date of Subscription/Credits Expiration",
            value="N/A")

if true_details['Credits'] == 0:
    st.error("You don't have credits or a subscription active! Renew your plan.")

col3, col4 = st.columns([1,1])
with col3:
    st.subheader('ACTIONS')
    st.markdown(
        f"""
        <div class="container">
            <h3>Renew Your Subscription</h3>
            <p>Subscription expired? Ran out of credits? Need to extend your subscription? Renew it here!</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("Renew Plan", key="AButton1", use_container_width=True):
        st.switch_page(st.session_state.pages['purchase'])
    st.markdown(
        f"""
        <div class="container">
            <h3>Submit A Question</h3>
            <p>This is the place to submit any of your questions! (Be mindful of your credits!)</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("Submission form", key="AButton2", use_container_width=True):
        st.switch_page(st.session_state.pages['submit'])
    st.markdown(
        f"""
        <div class="container">
            <h3>Addressed Questions</h3>
            <p>Check this regularly for your tutor's responses to your questions!</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("See your addressed submissions", key="AButton4", use_container_width=True):
        st.switch_page(st.session_state.pages['view'])
    st.markdown(
        f"""
        <div class="container">
            <h3>Questions Archive</h3>
            <p>Have a look at your previous resolved questions and their message threads, if you ever forget how to do a similar question.</p>
        </div>
        """,
        unsafe_allow_html=True)
    if st.button("Go to Archive", key="AButton8", use_container_width=True):
        st.switch_page(st.session_state.pages['q_archive'])
    

with col4:
    st.markdown(
        f"""
        <div class="container">
            <h3>FEEDBACK</h3>
            <p>Feel free to send feedback down below. Your feedback helps me improve my tutoring service!</p>
        </div>
        """,
        unsafe_allow_html=True)
    st.link_button(label="Feedback form",
    url="https://docs.google.com/forms/d/e/1FAIpQLSdjQXbFm1p-xLCkj8BhYTB0w5bpI1ohCK7MwOghbpk9p1Jg2g/viewform?usp=header",
    use_container_width=True)
    st.info("Fill the feedback form for 5 free credits! ALPHA 1.0 AND BETA 1.0 USERS ONLY! Email me the evidence: jordannio.tyler@gmail.com")
    st.markdown(
        f"""
        <div class="container">
            <h3>BUG REPORT</h3>
            <p>If you face any technical difficulties or struggles, please drop them here.</p>
        </div>
        """,
        unsafe_allow_html=True)
    st.link_button(label="Report issues",
    url="https://docs.google.com/forms/d/e/1FAIpQLSf6oZIB3xdHxCRtKdPox7CAfoB1JI7tV7VlGrcI3zxoiB2jaw/viewform?usp=publish-editor",
    use_container_width=True)

if st.sidebar.button("Log Out"):
    st.session_state.login_state = 'guest'
    st.switch_page(st.session_state.pages['login'])
