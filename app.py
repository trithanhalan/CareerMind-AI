#!/usr/bin/env python3
"""
CareerMind AI — Intelligent Career Transition Advisor
Helps professionals plan career pivots using AI-powered skill gap analysis,
role matching, and personalized learning roadmaps.
"""

import streamlit as st
import json
from datetime import datetime

# ──────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────

ROLE_DATABASE = {
    "Technical SDR": {
        "description": "Technical Sales Development Representative",
        "required_skills": ["CRM (Salesforce/HubSpot)", "Cold Email/LinkedIn Outreach", "Technical Discovery Calls", "Pipeline Management", "Product Knowledge", "Objection Handling"],
        "nice_to_have": ["SQL", "API Knowledge", "Industry Certifications"],
        "salary_range": "$55K-$85K + Commission",
        "growth_path": "SDR → AE → Sales Manager → VP Sales"
    },
    "Business Analyst": {
        "description": "Business Analyst / Product Analyst",
        "required_skills": ["Requirements Gathering", "Stakeholder Management", "SQL", "Data Visualization", "Agile/Scrum", "JIRA/Confluence"],
        "nice_to_have": ["Python", "Tableau/Power BI", "A/B Testing"],
        "salary_range": "$65K-$100K",
        "growth_path": "BA → Senior BA → Product Manager → Director of Product"
    },
    "AI Product Manager": {
        "description": "AI/ML Product Manager",
        "required_skills": ["Product Strategy", "ML Fundamentals", "Data Analysis", "PRD Writing", "Cross-functional Leadership", "A/B Testing"],
        "nice_to_have": ["Python", "SQL", "ML Ops", "LLM Prompt Engineering"],
        "salary_range": "$100K-$160K",
        "growth_path": "APM → PM → Senior PM → Director → VP Product"
    },
    "Data Analyst": {
        "description": "Data Analyst / Analytics Engineer",
        "required_skills": ["SQL (Advanced)", "Python/R", "Data Visualization", "Statistical Analysis", "ETL/Data Pipelines", "Business Storytelling"],
        "nice_to_have": ["dbt", "Airflow", "Cloud Platforms (AWS/GCP)"],
        "salary_range": "$60K-$95K",
        "growth_path": "Data Analyst → Senior DA → Analytics Manager → Head of Analytics"
    },
    "Solutions Engineer": {
        "description": "Solutions Engineer / Sales Engineer",
        "required_skills": ["Technical Presentations", "API Integration", "Problem Solving", "Customer-facing Communication", "Product Demo Skills", "Technical Writing"],
        "nice_to_have": ["Python", "Cloud Certifications", "Industry Knowledge"],
        "salary_range": "$90K-$140K + Bonus",
        "growth_path": "SE → Senior SE → Solutions Architect → VP Solutions"
    }
}

LEARNING_RESOURCES = {
    "SQL": {"type": "Technical", "free": "SQLBolt, Mode Analytics SQL Tutorial", "paid": "DataCamp SQL Track", "time": "2-4 weeks"},
    "Python": {"type": "Technical", "free": "Python.org Tutorial, Automate the Boring Stuff", "paid": "DataCamp Python Track", "time": "4-8 weeks"},
    "Stakeholder Management": {"type": "Soft Skill", "free": "PMI Resources, LinkedIn Learning (free trial)", "paid": "Coursera PM Specialization", "time": "2-3 weeks"},
    "CRM (Salesforce/HubSpot)": {"type": "Tool", "free": "Salesforce Trailhead, HubSpot Academy", "paid": "Salesforce Admin Cert ($200)", "time": "3-6 weeks"},
    "Cold Email/LinkedIn Outreach": {"type": "Sales", "free": "SalesCamp (if available), YouTube", "paid": "Lavender.ai, Apollo.io courses", "time": "1-2 weeks"},
    "Data Visualization": {"type": "Technical", "free": "Tableau Public, Google Data Studio", "paid": "Tableau Desktop Cert", "time": "2-4 weeks"},
    "ML Fundamentals": {"type": "Technical", "free": "Google ML Crash Course, fast.ai", "paid": "Andrew Ng ML Specialization", "time": "6-10 weeks"},
    "Product Strategy": {"type": "Business", "free": "Lenny's Newsletter, Product School YouTube", "paid": "Reforge, Product School", "time": "4-8 weeks"},
    "Agile/Scrum": {"type": "Methodology", "free": "Scrum Guide, Agile Manifesto", "paid": "CSM/PSM Certification ($500-1000)", "time": "1-2 weeks"},
}

# ──────────────────────────────────────────────
# Streamlit App
# ──────────────────────────────────────────────

st.set_page_config(
    page_title="CareerMind AI — Career Transition Advisor",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    .stApp {
        font-family: 'Inter', sans-serif;
    }
    
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 16px;
        color: white;
        margin-bottom: 2rem;
    }
    
    .main-header h1 {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    
    .main-header p {
        font-size: 1.1rem;
        opacity: 0.9;
    }
    
    .skill-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.85rem;
        margin: 3px;
        font-weight: 500;
    }
    
    .skill-have {
        background-color: #d4edda;
        color: #155724;
        border: 1px solid #c3e6cb;
    }
    
    .skill-gap {
        background-color: #f8d7da;
        color: #721c24;
        border: 1px solid #f5c6cb;
    }
    
    .skill-nice {
        background-color: #fff3cd;
        color: #856404;
        border: 1px solid #ffeeba;
    }
    
    .metric-card {
        background: #f8f9fa;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        border: 1px solid #e9ecef;
    }
    
    .metric-card h2 {
        font-size: 2rem;
        font-weight: 700;
        margin: 0;
    }
    
    .metric-card p {
        font-size: 0.9rem;
        color: #6c757d;
        margin: 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🧠 CareerMind AI</h1>
    <p>Intelligent Career Transition Advisor — Find your path, bridge the gap</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("👤 Your Profile")
    
    current_role = st.text_input("Current Role", placeholder="e.g., Senior Business Analyst")
    years_experience = st.slider("Years of Experience", 0, 20, 5)
    
    st.subheader("Your Current Skills")
    all_skills = sorted(set(
        skill 
        for role in ROLE_DATABASE.values() 
        for skill in role["required_skills"] + role["nice_to_have"]
    ))
    
    user_skills = st.multiselect(
        "Select skills you have",
        all_skills,
        default=[]
    )
    
    st.subheader("🎯 Target Roles")
    target_roles = st.multiselect(
        "Select roles you're interested in",
        list(ROLE_DATABASE.keys()),
        default=[]
    )

# Main Content
if not target_roles:
    st.info("👈 Select your current skills and target roles in the sidebar to get started!")
    
    st.subheader("📊 Available Career Paths")
    for role_name, role_data in ROLE_DATABASE.items():
        with st.expander(f"**{role_name}** — {role_data['description']}"):
            st.write(f"💰 **Salary Range:** {role_data['salary_range']}")
            st.write(f"📈 **Growth Path:** {role_data['growth_path']}")
            st.write("**Required Skills:**")
            skills_html = " ".join([f'<span class="skill-badge skill-gap">{s}</span>' for s in role_data["required_skills"]])
            st.markdown(skills_html, unsafe_allow_html=True)
else:
    # Analysis
    for role_name in target_roles:
        role = ROLE_DATABASE[role_name]
        
        st.header(f"🎯 {role_name}")
        st.caption(f"{role['description']} | {role['salary_range']}")
        
        # Calculate gaps
        required = set(role["required_skills"])
        nice = set(role["nice_to_have"])
        have = set(user_skills)
        
        skills_met = required & have
        skills_gap = required - have
        nice_have = nice & have
        nice_gap = nice - have
        
        match_pct = len(skills_met) / len(required) * 100 if required else 0
        
        # Metrics row
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Match Score", f"{match_pct:.0f}%")
        with col2:
            st.metric("Skills Met", f"{len(skills_met)}/{len(required)}")
        with col3:
            st.metric("Gaps to Fill", f"{len(skills_gap)}")
        with col4:
            st.metric("Bonus Skills", f"{len(nice_have)}/{len(nice)}")
        
        # Skill breakdown
        col_left, col_right = st.columns(2)
        
        with col_left:
            st.subheader("✅ Skills You Have")
            if skills_met:
                for skill in sorted(skills_met):
                    st.markdown(f'<span class="skill-badge skill-have">✓ {skill}</span>', unsafe_allow_html=True)
            else:
                st.write("None of the required skills match yet.")
        
        with col_right:
            st.subheader("🔴 Skills to Build")
            if skills_gap:
                for skill in sorted(skills_gap):
                    st.markdown(f'<span class="skill-badge skill-gap">✗ {skill}</span>', unsafe_allow_html=True)
            else:
                st.success("🎉 You have all required skills!")
        
        # Learning Roadmap
        if skills_gap:
            st.subheader("📚 Personalized Learning Roadmap")
            
            total_weeks = 0
            for i, skill in enumerate(sorted(skills_gap), 1):
                if skill in LEARNING_RESOURCES:
                    res = LEARNING_RESOURCES[skill]
                    with st.expander(f"**Step {i}: {skill}** ({res['type']}) — ~{res['time']}"):
                        st.write(f"🆓 **Free:** {res['free']}")
                        st.write(f"💳 **Paid:** {res['paid']}")
                        st.write(f"⏱️ **Estimated Time:** {res['time']}")
                else:
                    with st.expander(f"**Step {i}: {skill}** — Research needed"):
                        st.write("Search for courses on Coursera, Udemy, or YouTube for this skill.")
        
        # Growth path
        st.subheader("📈 Career Trajectory")
        st.info(f"**Path:** {role['growth_path']}")
        
        st.divider()
    
    # Summary
    if len(target_roles) > 1:
        st.header("📊 Comparison Summary")
        comparison_data = []
        for role_name in target_roles:
            role = ROLE_DATABASE[role_name]
            required = set(role["required_skills"])
            have = set(user_skills)
            match = len(required & have) / len(required) * 100 if required else 0
            gaps = len(required - have)
            comparison_data.append({
                "Role": role_name,
                "Match %": f"{match:.0f}%",
                "Gaps": gaps,
                "Salary": role["salary_range"]
            })
        
        st.table(comparison_data)
        
        best_match = max(comparison_data, key=lambda x: float(x["Match %"].rstrip("%")))
        st.success(f"🏆 **Best match based on current skills:** {best_match['Role']} ({best_match['Match %']})")

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #6c757d;'>"
    "Built by <a href='https://github.com/trithanhalan'>Alan</a> | "
    "CareerMind AI — Your intelligent career transition advisor"
    "</p>",
    unsafe_allow_html=True
)
