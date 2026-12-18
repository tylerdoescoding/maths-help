import streamlit as st
import main.inject_css as style

import importlib
importlib.reload(style)
style.CSS()

st.title("PURCHASE SUBSCRIPTION")
left, right = st.columns(2)
with left:
    st.markdown(
        f"""
        <div class="container">
            <h3><i>Your subscription plan</i></h3>
            <p><b>-20 credits/month</b> on homework questions</p>
            <p>-Responses within <b>24 hours</b>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        f"""
        <div class="container3">
            <h3>Price: RM50/month</h3>
            <p><i>(RM25/month for Alpha 1.0 and Beta 1.0 users)</i></p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("Make Payment", key="AButton6"):
        st.session_state.confirm_purchase = True
        st.switch_page(st.session_state.pages['payment'])
    if st.button("Back to Profile", key="AButton1"):
        st.switch_page(st.session_state.pages['student'])
with right:
    st.markdown(
        f"""
        <div class="container4">
            <h3><i>My Office Hours</i></h3>
            <p><b>Weekdays: </b>4pm - 9pm (GMT+8)</p>
            <p><b>Weekends and Malaysia Public Holidays: </b>12pm - 10pm (GMT+8)</p>
            <p>I might be closed on a very busy day, be patient:)</p>
        </div>
        """,
        unsafe_allow_html=True
        )