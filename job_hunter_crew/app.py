import streamlit as st
import sys
import threading
from main import run_job_hunter

st.set_page_config(page_title="Multi-Agent Job Hunter", layout="wide")

st.title("🤖 Multi-Agent Job Hunter Crew")
st.markdown("Enter your details in the sidebar to have AI agents find jobs, rewrite your CV, and generate interview prep.")

# Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("OpenAI API Key", type="password")
    
    st.header("🎯 Job Preferences")
    role = st.text_input("Role", value="Senior Software Engineer")
    industry = st.text_input("Industry", value="AI, Data, Tech")
    location = st.text_input("Location", value="Remote")
    
    skills = st.text_area("Key Skills (comma separated)", value="Python, React, AWS")
    
    experience_level = st.selectbox("Experience Level", ["Entry", "Mid-Level", "Senior", "Lead", "Executive"], index=2)
    
    target_companies = st.text_input("Target Companies (comma separated)", value="Startups, FAANG")
    exclude_keywords = st.text_input("Exclude Keywords (comma separated)", value="Intern, Unpaid")
    
    st.header("📄 Base CV")
    base_cv = st.text_area("Paste your markdown CV here", value="# John Doe\n\nExperienced Software Engineer...", height=200)

if st.button("🚀 Start Job Hunt Agents", use_container_width=True):
    if not api_key:
        st.error("Please enter your OpenAI API key in the sidebar.")
    else:
        # Build Preferences Dictionary
        preferences = {
            "role": role,
            "industry": industry,
            "location": location,
            "skills": [s.strip() for s in skills.split(',')],
            "experience_level": experience_level,
            "target_companies": [c.strip() for c in target_companies.split(',')],
            "exclude_keywords": [e.strip() for e in exclude_keywords.split(',')]
        }
        
        st.info("The agents are now working. This usually takes 1-3 minutes. Check your terminal for detailed logs.")
        
        with st.spinner("Crew is searching, optimizing, and writing..."):
            try:
                # Run the crew
                result = run_job_hunter(api_key, preferences, base_cv)
                
                st.success("Agents have completed their tasks!")
                st.markdown("### 🎉 Final Output")
                st.markdown(result)
            except Exception as e:
                st.error(f"An error occurred: {e}")
