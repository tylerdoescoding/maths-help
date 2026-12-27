import streamlit as st
import importlib, sqlite3
from pathlib import Path
import sys
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
import database.initialise_db as Initialise

importlib.reload(Initialise)
Initialise.init_db()
    
st.set_page_config(page_title="Tyler's Tutoring Service", layout="wide")
login = st.Page("login.py", title="Login Page")
admin = st.Page("admin.py", title="Admin Dashboard")
student = st.Page("student.py", title="Student Dashboard")
submit = st.Page("submit.py", title="Submission Form")
landing_page = st.Page("landing_page.py", title="Entry Page", default = True)
subscription = st.Page("purchase.py", title="Purchase a subscription")
payment = st.Page("payment.py", title="Confirm Payment")
register = st.Page("register.py", title="Create an account")
response = st.Page("response.py", title="Respond to Submissions")
topics = st.Page("add_topics.py", title="Add to Topics")
statistics = st.Page("statistics.py", title="View Your Statistics")
payment_approval = st.Page("payment_approval.py", title="See New Subscriptions")
view = st.Page("view_questions.py", title="View Your Submissions")
q_archive = st.Page("questions_archive.py", title="View Past Submissions")
a_archive = st.Page("answers_archive.py", title="View Past Solutions")

st.session_state.pages = {
    'login': login,
    'student': student,
    'admin': admin,
    'submit': submit,
    'landing_page': landing_page,
    'payment': payment,
    'register': register,
    'respond': response,
    'topic': topics,
    'stats': statistics,
    'approve': payment_approval,
    'purchase': subscription,
    'view': view,
    'q_archive': q_archive,
    'a_archive': a_archive
}

if "user_details" not in st.session_state:
    st.session_state.user_details = None

if "confirm_purchase" not in st.session_state:
    st.session_state.confirm_purchase = False

if "login_state" not in st.session_state:
    st.session_state.login_state = 'guest'

if "open" not in st.session_state:
    st.session_state.open = False

if "reject_state" not in st.session_state:
    st.session_state.reject_state = False

if "accept_q" not in st.session_state:
    st.session_state.accept_q = False

if "deny_q" not in st.session_state:
    st.session_state.deny_q = False

if st.session_state.login_state == 'guest':
    n = st.navigation([landing_page, login, register])
elif st.session_state.login_state == 'student':
    if not st.session_state.confirm_purchase:
        n = st.navigation([landing_page, student, submit, subscription, view, q_archive])
    else:
        n = st.navigation([payment])
elif st.session_state.login_state == 'admin':
    n = st.navigation([landing_page, admin, response, topics, statistics, payment_approval, a_archive])
n.run()
