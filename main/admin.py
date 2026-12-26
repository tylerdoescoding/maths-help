import streamlit as st
import pandas as pd
import importlib,time
import database.questions as Qs
import database.notif as notifs
import main.inject_css as style
from pathlib import Path
import sqlite3

importlib.reload(Qs)
importlib.reload(style)
importlib.reload(notifs)

style.CSS()
REPO_ROOT = Path(__file__).resolve().parent.parent
DBPath = REPO_ROOT / "UsersDatabase.db"

with sqlite3.connect(DBPath) as conn:
    tables = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")]
    counts = {t: conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in tables}

st.write({"db_path": str(DBPath), "counts": counts})

details = st.session_state.user_details
st.title(f"Welcome, {details['Username']}!")
if not notifs.FetchUnreadNotifs(details['user_id']):
    with st.popover("🔔", use_container_width=False):
        st.success('All caught up! No unread notifications.')
else:
    all = notifs.FetchUnreadNotifs(details['user_id'])
    st.info(f"{len(all)} unread notification(s)")
    with st.popover("🔔❗️", use_container_width=False):
        subs = notifs.FetchSubscriptionNotifs(details['user_id'])
        Questions = notifs.FetchQuestionNotifs(details['user_id'])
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
            notifs.MarkRead(details['user_id'])
            st.rerun()

col1, col2 = st.columns([1,3])
Questions = Qs.UpdateDataframe()
with col1:
    st.metric(label="Questions",
    value=len(Questions),
    )
with col2:
    st.header('Pending Submissions')
    st.info("Sorted in descending order of urgency")
    if Questions.empty:
        st.success("No Pending Submissions!")
    else:
        st.dataframe(Questions, hide_index=True)

st.subheader('ACTIONS')
col3, col4 = st.columns(2)
with col3:
    st.markdown(
        f"""
        <div class="container">
            <h3>Respond To Questions</h3>
            <p>Respond to your users' new enquiries, unseen, pending, or replying to!</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("Respond!",key="AButton3",use_container_width=True):
        if not Qs.UpdateDataframe().empty:
            st.switch_page(st.session_state.pages['respond'])
        else:
            st.toast('Nothing to respond to, please wait!')
    st.markdown(
        f"""
        <div class="container">
            <h3>Solution Archive</h3>
            <p>All your solutions and users' past enquiries are archived here. You can also classify them under certain topics here!</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("View your repository", key="AButton4",use_container_width=True):
        st.switch_page(st.session_state.pages['a_archive'])

with col4:
    st.markdown(
        f"""
        <div class="container">
            <h3>View New Payments</h3>
            <p>Check on this tab regularly for any new subscribers to view their payment evidence!</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("See Payments", key="AButton5",use_container_width=True):
        st.switch_page(st.session_state.pages['approve'])
    st.markdown(
        f"""
        <div class="container">
            <h3>Admin Analytics</h3>
            <p>View your subscribers over time, the number of questions you've answered, your response times, etc.</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("View Your Statistics!", key="AButton6",use_container_width=True):
        st.switch_page(st.session_state.pages['stats'])

if DBPath.exists():
    st.download_button(
        label = "Export SQLite DB regularly in case of server restarts!",
        data = DBPath.read_bytes(),
        file_name = DBPath.name,
        mime="application/x-sqlite3"
    )
else:
    st.info("Nothing to import just yet...")

uploaded_file = st.file_uploader("Restore your database snapshot:", type = ["db"])
if uploaded_file is not None and st.button("Apply"):
    data = uploaded_file.getvalue()
    if not data.startswith(b"SQLite format 3\x00"):
        st.error("Not a SQLite file.")
    else:
        DBPath.write_bytes(data)
        st.success("Database restored. Click the Rerun button to see changes.")

if st.sidebar.button("Log Out"):
    st.session_state.login_state = 'guest'
    st.switch_page(st.session_state.pages['login'])