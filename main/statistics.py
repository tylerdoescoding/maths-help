import streamlit as st
import main.inject_css as style
import importlib
importlib.reload(style)
style.CSS()

st.markdown(
    f"""
    <div style="
    margin: 20px;
    padding: 10px;
    border-radius: 10px;
    font-size: 40px;
    text-align: center;
    background-color: #FF0000;
    color: #000000;
    <span style="color:black;"><b>{"YOUR STATISTICS"}</b></span>
    </div>
    """,
    unsafe_allow_html=True
)
st.info("Building in the moment, coming soon...")
if st.button("Back to Profile", key="AButton1"):
    st.switch_page(st.session_state.pages['admin'])