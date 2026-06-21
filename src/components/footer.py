import streamlit as st

def footer_home():
    st.markdown("""
    <style>
    .footer {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        text-align: center;
        padding: 10px;
        background-color: transparent;
        color: white;
        font-size: 16px;
    }
    </style>

    <div class="footer">
        Created with ❤️ by Diya Sharma
    </div>
    """, unsafe_allow_html=True)