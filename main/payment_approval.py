import streamlit as st
import pandas as pd
import importlib
import database.questions as Qs
import database.sub as Subs
import database.notif as notifs
import main.inject_css as style
import time

importlib.reload(Qs)
importlib.reload(Subs)
importlib.reload(style)
importlib.reload(notifs)

style.CSS()

st.session_state.reject_state = False

st.title("New Purchases")
if Subs.SubscriptionsDataframe().empty:
    st.markdown(
    f"""
    <div class="container">
        <h3>No Pending Purchases!
    </div>
    """,
    unsafe_allow_html = True)
else:
    df = Subs.SubscriptionsDataframe()
    st.dataframe(df)
    target_id = int(st.number_input(label="Pick a User ID's purchase to respond to: ",min_value=0,step=1))
    if target_id is not None:
        if target_id in df["User ID"].values:
            months = df.loc[df["User ID"] == target_id, "Months"].iloc[0]
            st.image(Subs.FetchEvidence(target_id),caption="Student's evidence",width=300)
            left, right = st.columns(2)
            with left:
                if st.button("APPROVE", key="AButton3"):
                    text = "Your purchase was accepted. Enjoy your credits!"
                    notifs.SubscriptionUserNotif(target_id, text)
                    Subs.AddSubscription(target_id,months)
                    st.success('Successfully approved!')
                    time.sleep(2)
                    st.switch_page(st.session_state.pages['admin'])
            with right:
                if st.button("REJECT", key="RejectButton"):
                    st.session_state.reject_state = True
                if st.session_state.reject_state:
                    reason = st.text_input('Why reject?')
                    if st.button('SUBMIT'):
                        if reason is not None:
                            text = f"Your purchase was rejected. Reason: {reason}"
                            notifs.SubscriptionUserNotif(target_id, text)
                            Subs.RejectSubscription(target_id)
                            st.session_state.reject_state = False
                            st.error('Purchase rejected.')
                            time.sleep(2)
                            st.switch_page(st.session_state.pages['admin'])
                        else:
                            st.error('Must state reason!')
        else:
            st.error('This user ID does not have a pending purchase.')

if st.button("Back to Profile", key="AButton1"):
    st.switch_page(st.session_state.pages['admin'])



