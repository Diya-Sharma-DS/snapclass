import streamlit as st

def header_home():
    
    logo_url = "https://i.ibb.co/gMJ0Mc3s/Gemini-Generated-Image-bbalpabbalpabbal.png"  
    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px, margin-top:10px">
            <img src="{logo_url}" style="height: 100px; margin-bottom: 10px;" />  
            <h1 style="color: #E0E3FF; margin-top: 0;">SNAP CLASS</h1>
        </div> 
    """, unsafe_allow_html=True)
    