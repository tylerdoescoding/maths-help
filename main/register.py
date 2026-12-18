import streamlit as st
import pandas as pd
import database.users as users
import importlib

importlib.reload(users)

st.header("Create an Account")
if st.button("Already have an account? Sign in."):
    st.switch_page(st.session_state.pages['login'])
with st.form("login_form"):
    username = st.text_input("Enter your username:")
    password = st.text_input("Enter your password:", type="password")
    email = st.text_input("Enter your email:")
    login = st.form_submit_button("Create your account!")
if login:
    if users.AddUser(username, password, email):
        st.success('Account successfully created!')
        st.switch_page(st.session_state.pages['login'])
    else:
        st.error('Credentials already taken.')

        