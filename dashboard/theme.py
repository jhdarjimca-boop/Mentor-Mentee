import streamlit as st


def apply_theme():

    st.markdown("""
    <style>

    /* Hide Streamlit Default Menu */

    #MainMenu{
        visibility:hidden;
    }

    footer{
        visibility:hidden;
    }

    header{
        visibility:hidden;
    }

    /* Main Background */

    .stApp{

        background-color:#f5f7fb;

    }

    /* Metric Cards */

    div[data-testid="metric-container"]{

        background:white;

        border-radius:15px;

        padding:15px;

        border:1px solid #EAEAEA;

        box-shadow:0px 3px 12px rgba(0,0,0,0.08);

    }

    /* Buttons */

    .stButton>button{

        border-radius:10px;

        height:45px;

        width:100%;

        background:#4F46E5;

        color:white;

        font-weight:bold;

        border:none;

    }

    .stButton>button:hover{

        background:#3730A3;

        color:white;

    }

    /* DataFrame */

    .stDataFrame{

        border-radius:12px;

        overflow:hidden;

    }

    /* Sidebar */

    section[data-testid="stSidebar"]{

        background:#1E293B;

    }

    section[data-testid="stSidebar"] *{

        color:white;

    }

    /* Tabs */

    button[data-baseweb="tab"]{

        font-size:15px;

        font-weight:600;

    }

    </style>

    """,unsafe_allow_html=True)