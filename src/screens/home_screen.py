import streamlit as st
from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home

def home_screen():
    
    header_home()
    style_background_home()
    style_base_layout()
    
    
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.header("🧑‍🎓 I'm Student")
        st.markdown("<p style='color:#6B6B7A; font-size:0.85rem; margin-top:-8px;'>Mark yourself present with a photo or your voice.</p>", unsafe_allow_html=True)
        if st.button('Student Portal',icon=':material/arrow_outward:', icon_position='right'):
            st.session_state['login_type'] = 'student'
            st.rerun()
    with col2:
        st.header("🏫 I'm Teacher")
        st.markdown("<p style='color:#6B6B7A; font-size:0.85rem; margin-top:-8px;'>Snap a class photo, manage subjects, and track records.</p>", unsafe_allow_html=True)
        if st.button('Teacher Portal',icon=':material/arrow_outward:', icon_position='right', type='secondary'):
            st.session_state['login_type'] = 'teacher'
            st.rerun()

    st.markdown("""
        <style>
        @media (max-width: 700px) {
            .how-it-works-grid {
                flex-direction: column !important;
            }
        }
        </style>
        <div style="max-width: 760px; margin: 64px auto 80px; position: relative; z-index: 1;">
            <p style="text-align:center; font-size:0.78rem; font-weight:600; letter-spacing:0.06em; text-transform:uppercase; color:#0F6E56; margin-bottom: 28px;">How it works</p>
            <div class="how-it-works-grid" style="display:flex; justify-content:space-between; gap: 20px;">
                <div style="flex:1; min-width:0; position:relative; padding: 18px 16px; text-align:center;">
                    <div style="position:absolute; top:6px; left:6px; width:16px; height:16px; border-top:2px solid #CDEEE0; border-left:2px solid #CDEEE0;"></div>
                    <div style="position:absolute; bottom:6px; right:6px; width:16px; height:16px; border-bottom:2px solid #CDEEE0; border-right:2px solid #CDEEE0;"></div>
                    <p style="font-size:0.78rem; font-weight:700; color:#0F6E56; margin:0 0 6px;">01</p>
                    <p style="font-size:0.88rem; font-weight:600; color:#1A1A2E; margin:0 0 4px;">Snap a photo</p>
                    <p style="font-size:0.78rem; color:#6B6B7A; margin:0;">Point a camera at the room</p>
                </div>
                <div style="flex:1; min-width:0; position:relative; padding: 18px 16px; text-align:center;">
                    <div style="position:absolute; top:6px; left:6px; width:16px; height:16px; border-top:2px solid #CDEEE0; border-left:2px solid #CDEEE0;"></div>
                    <div style="position:absolute; bottom:6px; right:6px; width:16px; height:16px; border-bottom:2px solid #CDEEE0; border-right:2px solid #CDEEE0;"></div>
                    <p style="font-size:0.78rem; font-weight:700; color:#0F6E56; margin:0 0 6px;">02</p>
                    <p style="font-size:0.88rem; font-weight:600; color:#1A1A2E; margin:0 0 4px;">Faces get matched</p>
                    <p style="font-size:0.78rem; color:#6B6B7A; margin:0;">Every student, identified instantly</p>
                </div>
                <div style="flex:1; min-width:0; position:relative; padding: 18px 16px; text-align:center;">
                    <div style="position:absolute; top:6px; left:6px; width:16px; height:16px; border-top:2px solid #CDEEE0; border-left:2px solid #CDEEE0;"></div>
                    <div style="position:absolute; bottom:6px; right:6px; width:16px; height:16px; border-bottom:2px solid #CDEEE0; border-right:2px solid #CDEEE0;"></div>
                    <p style="font-size:0.78rem; font-weight:700; color:#0F6E56; margin:0 0 6px;">03</p>
                    <p style="font-size:0.88rem; font-weight:600; color:#1A1A2E; margin:0 0 4px;">Attendance is saved</p>
                    <p style="font-size:0.78rem; color:#6B6B7A; margin:0;">No paperwork, no roll calls</p>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)
             
    footer_home()