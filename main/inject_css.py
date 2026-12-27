import streamlit as st

def CSS():
    st.markdown(
        """
        <style>
        .st-key-RejectButton button{
            background-color: #880000;
            color: black;
            border-radius: 3px;
            border: 4px solid black;
            transition: 0.5s;
        }
        .st-key-RejectButton button:hover{
            background-color: #FF0099 !important;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <style>
        .st-key-AButton1 button{
            background-color: #880000;
            color: black;
            border-radius: 3px;
            border: 4px solid black;
            transition: 0.5s;
        }
        .st-key-AButton1 button:hover{
            background-color: #00FF99 !important;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <style>
        .st-key-AButtonLogin button{
            background-color: #880000;
            color: black;
            border-radius: 3px;
            border: 4px solid black;
            transition: 0.5s;
            padding: 15px 30px;
        }
        .st-key-AButtonLogin p{
            font-size: 24px !important;
        }
        .st-key-AButtonLogin button:hover{
            background-color: #00FF99 !important;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )   
    st.markdown(
        """
        <style>
        .st-key-AButton2 button{
            background-color: #888800;
            color: black;
            border-radius: 3px;
            border: 4px solid black;
            transition: 0.5s;
        }
        .st-key-AButton2 button:hover{
            background-color: #00FF99 !important;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <style>
        .st-key-AButton3 button{
            background-color: #008888;
            color: black;
            border-radius: 3px;
            border: 4px solid black;
            transition: 0.5s;
        }
        .st-key-AButton3 button:hover{
            background-color: #00FF99 !important;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <style>
        .st-key-AButton4 button{
            background-color: #0088FF;
            color: black;
            border-radius: 3px;
            border: 4px solid black;
            transition: 0.5s;
        }
        .st-key-AButton4 button:hover{
            background-color: #00FF99 !important;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True)
    st.markdown(
        """
        <style>
        .st-key-AButton5 button{
            background-color: #0000FF;
            color: black;
            border-radius: 3px;
            border: 4px solid black;
            transition: 0.5s;
        }
        .st-key-AButton5 button:hover{
            background-color: #00FF99 !important;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True)
    st.markdown(
        """
        <style>
        .st-key-AButton6 button{
            background-color: #880088;
            color: black;
            border-radius: 3px;
            border: 4px solid black;
            transition: 0.5s;
        }
        .st-key-AButton6 button:hover{
            background-color: #00FF99 !important;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <style>
        .st-key-AButton7 button{
            background-color: #006737;
            color: black;
            border-radius: 3px;
            border: 4px solid black;
            transition: 0.5s;
        }
        .st-key-AButton7 button:hover{
            background-color: #00FF99 !important;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <style>
        .st-key-AButton8 button{
            background-color: #3818ff;
            color: black;
            border-radius: 3px;
            border: 4px solid black;
            transition: 0.5s;
        }
        .st-key-AButton8 button:hover{
            background-color: #00FF99 !important;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <style>
        .st-key-RoundButton button{
            background-color: #880000;
            color: black;
            border-radius: 20px;
            border: 2px solid black;
            transition: 0.5s;
        }
        .st-key-RoundButton button:hover{
            background-color: #00FF99 !important;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <style>
        div[data-testid="stMetric"]{
            border: 1px solid #FF0000 !important;
            border-radius: 10px !important;
            padding: 20px !important;
            box-shadow: 8px 8px 12px rgba(0,0,100,0.5);
        }
        </style>
        """,
        unsafe_allow_html=True)
    st.markdown(
        """
        <style>
        div[data-testid="stMetricValue"]{
            font-size: 2.5rem !important;
            font-weight: 600 !important;
        }
        </style>
        """,
        unsafe_allow_html=True)
    st.markdown(
        """
        <style>
        div[data-testid="stPopover"] button{
            background-color: #397abb !important;
            border-radius: 5px !important;
            border: 2px solid #880000 !important;
            transition: 0.5s;
        }
        div[data-testid="stPopover"] button:hover{
            background-color: #00FF99 !important;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True)
    st.markdown(
        """
        <style>
        .container{
            background: linear-gradient(120deg, #142952 100%) !important;
            border: 2px solid #0000CC !important;
            border-radius: 8px !important;
            margin-bottom: 13px !important;
            padding: 4px !important;
            box-shadow: 4px 4px 4px rgba(75,0,0,0.5) !important;
            transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1),
                        border-color 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }
        .container:hover{
            border-color: #00FF99 !important;
            transform: translateY(-2px) !important;
        }
        </style>
        """,
        unsafe_allow_html=True)
    st.markdown(   
        """
        <style>
        .container2{
            background: linear-gradient(120deg, #1E37A1 100%) !important;
            border: 3px dashed #396D69 !important;
            border-radius: 8px !important;
            margin-top: 10px !important;
            margin-bottom: 18px !important;
            padding: 4px !important;
            text-align: center !important;
            box-shadow: 4px 4px 4px rgba(0,0,75,0.5) !important;
            transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1),
                        border-color 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }
        .container2:hover{
            border-color: #00FF99 !important;
            transform: translateY(-2px) !important;
        }
        </style>
        """,
        unsafe_allow_html=True)
    st.markdown(    
        """
        <style>
        .container3{
            background: linear-gradient(120deg, #2b0b2b 100%) !important;
            border: 2px solid #0000CC !important;
            border-radius: 8px !important;
            margin-bottom: 13px !important;
            padding: 4px !important;
            box-shadow: 4px 4px 4px rgba(0,75,0,0.5) !important;
            transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1),
                        border-color 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }
        .container3:hover{
            border-color: #00FF99 !important;
            transform: translateY(-2px) !important;
        }
        </style>
        """,
        unsafe_allow_html=True)
    st.markdown(   
        """
        <style>
        .container4{
            background: linear-gradient(120deg, #1E17A1 100%) !important;
            border: 3px solid #396D96 !important;
            border-radius: 8px !important;
            margin-top: 10px !important;
            margin-bottom: 18px !important;
            padding: 4px !important;
            box-shadow: 4px 4px 4px rgba(0,0,75,0.5) !important;
            transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1),
                        border-color 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }
        .container4:hover{
            border-color: #00FF99 !important;
            transform: translateY(-2px) !important;
        }
        </style>
        """,
        unsafe_allow_html=True)
    st.markdown(   
        """
        <style>
        .container5{
            background: linear-gradient(120deg, #94103B 100%) !important;
            border: 3px solid #74204C !important;
            border-radius: 8px !important;
            margin-top: 10px !important;
            margin-bottom: 18px !important;
            padding: 4px !important;
            box-shadow: 4px 4px 4px rgba(0,0,75,0.5) !important;
            transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1),
                        border-color 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }
        .container5:hover{
            border-color: #9900FF !important;
            transform: translateY(-2px) !important;
        }
        </style>
        """,
        unsafe_allow_html=True)
    st.markdown(   
        """
        <style>
        .container6{
            background: linear-gradient(120deg, #43C197 100%) !important;
            border: 3px solid #1647DB !important;
            border-radius: 8px !important;
            margin-top: 10px !important;
            margin-bottom: 18px !important;
            padding: 4px !important;
            box-shadow: 4px 4px 4px rgba(0,0,75,0.5) !important;
            transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1),
                        border-color 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }
        .container6:hover{
            border-color: #9900FF !important;
            transform: translateY(-2px) !important;
        }
        </style>
        """,
        unsafe_allow_html=True)
    st.markdown(
         """
         <style>
         .block-container [data-testid="stVerticalBlock"] {
            gap: 0.4rem !important;
        }
         </style>
         """,
         unsafe_allow_html=True)
