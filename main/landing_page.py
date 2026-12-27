import streamlit as st
import main.inject_css as style
import importlib
from pathlib import Path
importlib.reload(style)

style.CSS()
path = Path(__file__).resolve().parent.parent
true_path = path / "assets" / "Tyler Jordannio Krisanto (CV:Portfolio).pdf"

st.markdown(
    f"""
    <div class="container2">
        <h1><b>What does my Mathematics Homework Service offer?</b></h1>
        <h3>A Product By: Tyler Jordannio Krisanto</h3>
        <h3>Version Alpha 1.0</h3>
    </div>
    """,
    unsafe_allow_html=True
)
left, right = st.columns(2)
with left:
    st.markdown(
        f"""
        <div class="container">
            <h3><b>My responses provide:</b></h3>
            <p style="font-size: 20px;">1. Worked Solutions and Explanations</p>
            <p style="font-size: 20px;">2. Common Pitfalls to Avoid</p>
            <p style="font-size: 20px;">3. Feedback with Given Attempts</p>
            <p style="font-size: 20px;">4. Similar Practice Questions</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button('Log in/Register now!',key="AButtonLogin"):
        if st.session_state.login_state == 'guest':
            st.switch_page(st.session_state.pages['login'])
        else:
            st.warning("you are already logged in.")
with right:
    st.markdown(
        f"""
        <div class="container3">
            <h3>Real Human Support. Personalised Answers. <b>Only RM50/month.</b></h3>
            <h3>(50% off (RM25/month) for Alpha 1.0 and Beta 1.0 users!)</h3>
            <h3><b>Your monthly purchase includes:</b></h3>
            <p style="font-size: 20px;">-20 credits. Help whenever you need.</p>
            <p style="font-size: 20px;">-Responses within 24 hours. No endless waiting or uncertainty.</p>
            <p style="font-size: 20px;">-Real, authentic human help. Human support with contextual understanding tailored to your needs.</p>
        </div>
        """,
        unsafe_allow_html=True
    )
st.markdown(
    f"""
    <div class="container2">
        <h2><b>WHO AM I?</b></h2>
    </div>
    """,
    unsafe_allow_html=True
)
st.markdown(
    f"""
    <div style="
        margin:10px;
        padding:20px;
        border-radius:10px;
        font-size:20px;
        <p style="color:black;">
        My name is Tyler Jordannio Krisanto, and I am a 16-year old Indonesian student currently studying A-Levels in Malaysia. 
        To me, the beauty of mathematics is not matched by any other discipline,
        and I have a burning passion to share my knowledge with the world. 
        I believe mathematics is not a subject to be merely learned and memorised, but 
        rather one that should be truly understood and appreciated.
        This fueled my desire to help others not just solve mathematical problems, but understand them to the deepest extent.
        This project is an intersection with my newfound interest in coding, 
        my undying love for mathematics, and my want to help others understand the 
        majectic world the subject brings.</p>
    </div>
    """,
    unsafe_allow_html=True
)

if true_path.exists():
    st.download_button(
        label = "Open/download my detailed portfolio!",
        data = true_path.read_bytes(),
        file_name = "Tyler's Portfolio.pdf",
        mime = "application/pdf",
    )
else:
    st.warning("Portfolio PDF not available for download yet.")

st.markdown(
    f"""
    <div class="container2">
        <h2><b>My Purpose</b></h2>
    </div>
    """,
    unsafe_allow_html=True
)
st.markdown(
    f"""
    <div style="
        margin:10px;
        padding:20px;
        border-radius:10px;
        font-size:20px;
        <p style="color:black;"> 
        In case you're wondering, in this era of AI dominance where you can ask ChatGPT (or another model) for absolutely free
        and I am offering my help for a cost, then why do I bother embarking in this mission? This is because there are key things 
        about a human tutor's response that are unreplicable by AI. </p>
    </div>
    """,
    unsafe_allow_html=True
)
l2, r2 = st.columns(2)
with l2:
    st.markdown(
    f"""
    <div class="container5">
        <h3><b>(most) AI websites:</b></h3>
        <p style="font-size: 20px;">❌ Only <i>see</i> a response</p>
        <p style="font-size: 20px;">❌ Only answer the question on hand</p>
        <p style="font-size: 20px;">❌ Give highly generic hints/solutions</p>
    </div>
    """,
    unsafe_allow_html=True
    )
with r2:
    st.markdown(
    f"""
    <div class="container6">
        <h3><b>Human tutors:</b></h3>
        <p style="font-size: 20px;">✅ Understand the context of the response</p>
        <p style="font-size: 20px;">✅ Acknowledge a student's true situation</p>
        <p style="font-size: 20px;">✅ Have human memory and can tailor help to the student</p>
    </div>
    """,
    unsafe_allow_html=True
    )
st.markdown(
    f"""
    <div class="container2">
        <h2><b>Technical Notes</b></h2>
    </div>
    """,
    unsafe_allow_html=True
)
st.markdown(
    f"""
    <div style="
        margin:10px;
        padding:20px;
        border-radius:10px;
        font-size:20px;
        <p style="color:black;"> 1. Because this website does not track cookies (for the time being), 
        you will need to sign back in if you refresh the page.</p>
        <p> 2. During Alpha 1.0, if you are not able to access your account, it can be due to a server restart, 
        as database files are ephemeral under Streamlit Community Cloud. Fear not, I will export a snapshot of the
        database regularly and once the file is back, the latest backup will be restored, though the most recent changes may not be recovered.</p>
    </div>
    """,
    unsafe_allow_html=True
)


