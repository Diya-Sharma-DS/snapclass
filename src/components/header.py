import streamlit as st

def header_home():
    
    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:10px; margin-top:10px; position:relative; z-index:1;">
            <h1 style="margin:0;">snap<span style="color:#0F6E56;">class</span></h1>
            <p style="margin:0; font-size:0.9rem;">attendance, captured in a snap</p>
            <p style="margin:6px 0 0; font-size:0.78rem; color:#9B9BA8;">Marks a class in under 10 seconds, no roll call needed</p>
        </div> 
    """, unsafe_allow_html=True)


def header_dashboard():
    
    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:flex-start; justify-content:center; position:relative; z-index:1;">
            <h2 style="margin:0;">snap<span style="color:#0F6E56;">class</span></h2>
            <p style="margin:0; font-size:0.85rem;">attendance, captured in a snap</p>
        </div> 
    """, unsafe_allow_html=True)