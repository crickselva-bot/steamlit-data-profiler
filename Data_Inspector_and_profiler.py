import streamlit as st
import pandas as pd

# ஆப் டைட்டில் மற்றும் மொபைல் வியூ செட்டப்
st.set_page_config(page_title="Global Data Inspector", page_icon="📊", layout="centered")

st.title("📊 Global Data Inspector")
st.write("உங்களுடைய CSV அல்லது Excel ஃபைலை அப்லோட் செய்து இன்ஸ்பெக்ட் பண்ணுங்க.")

# ஃபைல் அப்லோடர் பட்டன்
uploaded_file = st.file_uploader("ஃபைலை தேர்ந்தெடுக்கவும்", type=["csv", "xlsx"])

if uploaded_file is not None:
    # டேட்டாவை ரீட் செய்தல்
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
    
    st.success("✅ ஃபைல் வெற்றிகரமாக அப்லோட் செய்யப்பட்டது!")
    
    # குயிக் அனாலிசிஸ் மேட்ரிக்ஸ்
    col1, col2, col3 = st.columns(3)
    col1.metric("மொத்த ரோக்கள் (Rows)", df.shape[0])
    col2.metric("மொத்த காலம்கள் (Columns)", df.shape[1])
    col3.metric("டூப்ளிகேட் ரோக்கள் (Duplicate Rows) ", df.duplicated().sum())
    
    # டேட்டா பிரிவியூ
    st.subheader("👀 டேட்டா பிரிவியூ (First 5 Rows)")
    st.dataframe(df.head())
    
    # மிஸ்ஸிங் வேல்யூ செக்
    st.subheader("🔍 மிஸ்ஸிங் டேட்டா அனாலிசிஸ்")
    null_counts = df.isnull().sum()
    st.bar_chart(null_counts)
