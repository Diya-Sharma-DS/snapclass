import streamlit as st 

def style_background_home():
    
    st.markdown("""
        <style>
        
                .stApp{
                    background: #FAFAF7 !important;
                    position: relative;
                    overflow: hidden;
                }
                
                .stApp::before{
                    content: "";
                    position: fixed;
                    top: -80px;
                    left: -80px;
                    width: 320px;
                    height: 320px;
                    border-radius: 50%;
                    background: #CDEEE0;
                    opacity: 0.9;
                    filter: blur(2px);
                    z-index: -1;
                    pointer-events: none;
                    animation: drift1 14s ease-in-out infinite;
                }
                
                .stApp::after{
                    content: "";
                    position: fixed;
                    bottom: -100px;
                    right: -90px;
                    width: 360px;
                    height: 360px;
                    border-radius: 50%;
                    background: #FBEAF0;
                    opacity: 0.9;
                    filter: blur(2px);
                    z-index: -1;
                    pointer-events: none;
                    animation: drift2 18s ease-in-out infinite;
                }
                
                [data-testid="stAppViewContainer"], [data-testid="stMain"]{
                    position: relative !important;
                    z-index: 1 !important;
                }
                
                [data-testid="stMain"]{
                    display: flex !important;
                    flex-direction: column !important;
                    justify-content: center !important;
                    min-height: 100vh !important;
                }
                
                [data-testid="stMain"] .block-container{
                    width: 100%;
                }
                
                @keyframes drift1{
                    0%, 100% { transform: translate(0, 0) scale(1); }
                    33% { transform: translate(30px, 20px) scale(1.08); }
                    66% { transform: translate(-15px, 35px) scale(0.95); }
                }
                
                @keyframes drift2{
                    0%, 100% { transform: translate(0, 0) scale(1); }
                    33% { transform: translate(-25px, -30px) scale(1.05); }
                    66% { transform: translate(20px, -10px) scale(0.97); }
                }
                
                .stApp div[data-testid = "stColumn"]{
                    background-color: #FFFFFF !important;
                    padding: 2rem !important;
                    border-radius: 1rem !important;
                    position: relative;
                    z-index: 1;
                }
                
                .stApp div[data-testid = "stColumn"]:nth-of-type(1){
                    border: 1.5px solid #5DCAA5 !important;
                }
                
                .stApp div[data-testid = "stColumn"]:nth-of-type(2){
                    border: 1.5px solid #ED93B1 !important;
                }
                
                .stApp div[data-testid = "stColumn"]:nth-of-type(1) button{
                    background: #0F6E56 !important;
                }
                
                .stApp div[data-testid = "stColumn"]:nth-of-type(2) button{
                    background: #993556 !important;
                }
                
        </style>
               
               """
               , unsafe_allow_html=True)
    
def style_background_dashboard():
    
    st.markdown("""
        <style>
        
                .stApp{
                    background: #FAFAF7 !important;
                }
                
        </style>
               
               """
               , unsafe_allow_html=True)


def style_base_layout():
    
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');
        
        /* Hide Top Bar of streamlit */
        
       /* #MainMenu, footer, header{
            visibility: hidden;
        } */
        
        .block-container{
            padding-top:1.5rem !important;
        }

        h1{
            font-family: 'Outfit', sans-serif !important;
            font-weight: 600 !important;
            font-size: 2.25rem !important;
            letter-spacing: -0.02em !important;
            line-height:1.1 !important;
            margin-bottom: 0.25rem !important;
            color: #1A1A2E !important;
        }
        
         h2{
            font-family: 'Outfit', sans-serif !important;
            font-weight: 600 !important;
            font-size: 1.25rem !important;
            line-height:1.2 !important;
            margin-bottom: 0rem !important;
            color: #1A1A2E !important;
        }
        
        h3,h4,p{
            font-family: 'Outfit', sans-serif;
            color: #6B6B7A;
        }
        
        button{
            border-radius: 0.75rem !important;
            background-color: #0F6E56 !important;
            color: white !important;
            padding: 10px 20px !important;
            border: none !important;
            transition: transform 0.25s ease-in-out !important;
            
        }
        
        button p{
            color: white !important;
        }
        
        button[kind='secondary']{
            background-color: #1A1A2E !important;
        }
        
        button[kind='tertiary']{
            border-radius: 0.75rem !important;
            background-color: #993556  !important;
            color: white !important;
            padding: 10px 20px !important;
            border: none !important;
            transition: transform 0.25s ease-in-out !important;
            
        }
        button:hover{
            transform: scale(1.05)
        }
        
        </style>
               
               """
               , unsafe_allow_html=True)