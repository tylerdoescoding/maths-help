import streamlit as st
import pandas as pd
import database.users as users
import importlib

importlib.reload(users)

st.header("Log In Form")
if st.button("Don't have an account? Register now!"):
    st.switch_page(st.session_state.pages['register'])
with st.form("login_form"):
    username = st.text_input("Enter your username:")
    password = st.text_input("Enter your password:", type="password")
    login = st.form_submit_button("Log In")
if login:
    if username != '' and password != '':
        st.session_state.user_details = users.FindUser(username, password)
        if st.session_state.user_details is not None:
            st.session_state.username = username
            if st.session_state.user_details['IsAdmin'] == 1:
                st.session_state.login_state = 'admin'
                st.switch_page(st.session_state.pages['admin'])
            else:
                st.session_state.login_state = 'student'
                st.switch_page(st.session_state.pages['student'])
        else:
            st.error('Invalid credentials.')
    else:
        st.error('Must fill in all fields.')

