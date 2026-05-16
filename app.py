import streamlit as st
import time

# Import custom utility functions
from utils.ui import apply_custom_css, render_metric_card, render_glass_card, render_skeleton_loader
from utils.extraction import extract_text
import plotly.express as px
import plotly.graph_objects as go
from utils.analysis import analyze_resume
from utils.llm import compare_resumes, analyze_resume_detailed, generate_interview_questions, optimize_resume
from utils.report import generate_pdf_report

# Use Streamlit secrets or environment variables for the API Key
OPENROUTER_API_KEY = st.secrets.get("OPENROUTER_API_KEY", "YOUR_OPENROUTER_API_KEY")
# Configure the Streamlit page
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS for styling
apply_custom_css()

def render_sidebar():
    """Renders the sidebar navigation and settings."""
    with st.sidebar:
        st.markdown("<h1 style='text-align: center; color: #00E5FF;'>AI Resume Analyzer</h1>", unsafe_allow_html=True)
        st.markdown("---")
        
        # Navigation
        st.subheader("Navigation")
        
        # Define pages
        pages = ["Dashboard", "Resume Analysis", "Resume Comparison", "Resume Optimizer"]
        
        # Determine index from session state
        if "page" not in st.session_state:
            st.session_state.page = "Dashboard"
        
        try:
            page_index = pages.index(st.session_state.page)
        except ValueError:
            page_index = 0
            
        page = st.radio("Go to", pages, index=page_index, label_visibility="collapsed", key="nav_radio")
        
        # Update session state if radio changed
        if page != st.session_state.page:
            st.session_state.page = page
            st.rerun()
        
        st.markdown("---")
        
        # Settings / Job Role Selection
        st.subheader("Target Job Role")
        job_role = st.selectbox(
            "Select your target role:",
            [
                "Data Analyst",
                "Data Scientist",
                "Python Developer",
                "Web Developer",
                "Machine Learning Engineer",
                "Software Engineer"
            ]
        )
        
        st.markdown("---")
        st.info("💡 Pro Tip: Select the job role before uploading your resume for better keyword matching.")
        
        return page, job_role

def render_dashboard_page():
    """Renders the main dashboard page."""
    # Top Header
    col1, col2 = st.columns([4, 1])
    with col1:
        st.markdown("<h1 class='text-gradient'>AI Resume Analyzer</h1>", unsafe_allow_html=True)
        st.markdown("<p style='color: #A0ABBA; font-size: 1.2rem;'>Smart insights to boost your career</p>", unsafe_allow_html=True)
    with col2:
        st.markdown("<div style='text-align: right;'><h1 style='font-size: 3.5rem; margin: 0; filter: drop-shadow(0 0 10px rgba(0,229,255,0.5));'>🤖</h1></div>", unsafe_allow_html=True)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Stats Row
    scol1, scol2, scol3, scol4 = st.columns(4)
    
    analysis = st.session_state.get("analysis_results")
    
    with scol1:
        score_val = f"{analysis['score']}%" if analysis else "0%"
        render_metric_card("ATS Score", score_val, "🎯")
    with scol2:
        # Placeholder for total count, or use a dummy value
        render_metric_card("Resumes Analyzed", "1,204", "📄")
    with scol3:
        top_skill = analysis["found_skills"][0] if analysis and analysis["found_skills"] else "None"
        render_metric_card("Top Skill", top_skill, "🏆")
    with scol4:
        match_rate = f"{analysis['score']}%" if analysis else "0%"
        render_metric_card("Match Rate", match_rate, "⚡")
        
    # Charts Row
    st.markdown("<br>", unsafe_allow_html=True)
    ccol1, ccol2 = st.columns(2)
    
    with ccol1:
        st.markdown("<h3 style='color:#E0E6ED;'>Score Breakdown</h3>", unsafe_allow_html=True)
        
        if analysis:
            # Simple breakdown based on score
            s = analysis['score']
            values = [s * 0.6, s * 0.2, s * 0.15, s * 0.05]
            names = ['Skills', 'Experience', 'Keywords', 'Formatting']
        else:
            values = [0, 0, 0, 0]
            names = ['No Data', '', '', '']
            
        fig_pie = px.pie(
            values=values, 
            names=names,
            hole=0.4,
            color_discrete_sequence=['#00E5FF', '#0072FF', '#D000FF', '#FF1744']
        )
        fig_pie.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#E0E6ED'),
            margin=dict(t=10, b=10, l=10, r=10),
            showlegend=True
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        
    with ccol2:
        st.markdown("<h3 style='color:#E0E6ED;'>Skills Match</h3>", unsafe_allow_html=True)
        
        if analysis:
            matched_skills = analysis['found_skills'][:4]
            missing_skills = analysis['missing_skills'][:4]
            
            all_skills = matched_skills + missing_skills
            match_vals = [100] * len(matched_skills) + [0] * len(missing_skills)
            miss_vals = [0] * len(matched_skills) + [100] * len(missing_skills)
            
            fig_bar = go.Figure(data=[
                go.Bar(name='Matched', x=all_skills, y=match_vals, marker_color='#00E676'),
                go.Bar(name='Missing', x=all_skills, y=miss_vals, marker_color='#FF1744')
            ])
        else:
            fig_bar = go.Figure()
            fig_bar.add_annotation(text="Run analysis to see skills match", showarrow=False)
            
        fig_bar.update_layout(
            barmode='stack',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#E0E6ED'),
            margin=dict(t=10, b=10, l=10, r=10),
            yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.1)')
        )
        st.plotly_chart(fig_bar, use_container_width=True)
        
    # Insights and Skill Gap Row
    st.markdown("<br>", unsafe_allow_html=True)
    icol1, icol2 = st.columns([1.5, 1])
    
    with icol1:
        if analysis:
            insights_html = f"""
            <h3 style="color:#00E5FF; margin-top:0;">✨ Resume Insights</h3>
            <div class="insight-strength"><strong>ATS Score:</strong> {analysis['score']}% - {analysis['strength']}</div>
            """
            for rec in analysis['recommendations'][:3]:
                rec_clean = rec.replace("**", "").replace("🔹 ", "")
                cls = "insight-suggestion" if "Consider" in rec else "insight-strength" if "Great job" in rec else "insight-weakness"
                insights_html += f'<div class="{cls}">{rec_clean}</div>'
        else:
            insights_html = """
            <h3 style="color:#00E5FF; margin-top:0;">✨ Resume Insights</h3>
            <div class="insight-suggestion">Upload a resume to see detailed AI insights and recommendations.</div>
            """
        render_glass_card(insights_html)
        
    with icol2:
        if analysis:
            missing = analysis['missing_skills'][:5]
            skill_chips = "".join([f'<div class="skill-chip">{s}</div>' for s in missing])
            skill_gap_html = f"""
            <h3 style="color:#00E5FF; margin-top:0;">🔍 Skill Gap Analysis</h3>
            <p style="color:#E0E6ED; font-size: 0.9rem;">Missing key requirements for {st.session_state.get('job_role', 'role')}:</p>
            {skill_chips}
            <div style="margin-top: 15px; padding: 10px; background: rgba(0,229,255,0.1); border-radius: 8px; border-left: 3px solid #00E5FF;">
                <strong style="color:#00E5FF; font-size:0.9rem;">Next Step:</strong>
                <p style="margin:5px 0 0 0; font-size:0.85rem;">Use the Resume Optimizer to bridge these gaps.</p>
            </div>
            """
        else:
            skill_gap_html = """
            <h3 style="color:#00E5FF; margin-top:0;">🔍 Skill Gap Analysis</h3>
            <p style="color:#E0E6ED; font-size: 0.9rem;">No analysis data available yet.</p>
            """
        render_glass_card(skill_gap_html)
        
    # CTAs
    st.markdown("<br>", unsafe_allow_html=True)
    bcol1, bcol2, bcol3, _ = st.columns([1, 1, 1, 2])
    with bcol1:
        if st.button("✨ Improve Resume", type="primary", use_container_width=True):
            st.session_state.page = "Resume Optimizer"
            st.rerun()
            
    with bcol2:
        # Check if we have analysis results to download
        if "analysis_results" in st.session_state and st.session_state.analysis_results:
            pdf_data = generate_pdf_report(
                st.session_state.analysis_results, 
                st.session_state.get("job_role", "Data Analyst"),
                st.session_state.get("comparison_results")
            )
            if pdf_data:
                st.download_button(
                    label="📥 Download Report",
                    data=pdf_data,
                    file_name="Resume_Analysis_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                    type="secondary"
                )
            else:
                if st.button("📥 Download Report", type="secondary", use_container_width=True):
                    st.error("Failed to generate PDF report due to content formatting issues. Please try re-analyzing.")
        else:
            if st.button("📥 Download Report", type="secondary", use_container_width=True):
                st.warning("Please run a Resume Analysis first to generate a report.")
                
    with bcol3:
        if st.button("🔄 Re-analyze", type="secondary", use_container_width=True):
            # Clear relevant session state
            keys_to_keep = ["OPENROUTER_API_KEY"]
            for key in list(st.session_state.keys()):
                if key not in keys_to_keep:
                    del st.session_state[key]
            # Reset to analysis page
            st.session_state.page = "Resume Analysis"
            st.rerun()

def render_analysis_page(job_role):
    """Renders the resume analysis page."""
    st.title(f"📄 Resume Analysis for {job_role}")
    
    uploaded_file = st.file_uploader("Upload your resume (PDF or DOCX)", type=["pdf", "docx"])
    
    if uploaded_file is not None:
        with st.spinner("Analyzing your resume..."):
            # Simulate processing delay
            time.sleep(1.5)
            
            # Extract text
            extracted_text = extract_text(uploaded_file)
            
            # Run analysis
            analysis_results = analyze_resume(extracted_text, job_role)
            st.session_state.analysis_results = analysis_results
            st.session_state.extracted_text = extracted_text
            st.session_state.job_role = job_role
            
            score = analysis_results["score"]
            strength = analysis_results["strength"]
            found_skills = analysis_results["found_skills"]
            missing_skills = analysis_results["missing_skills"]
            recommendations = analysis_results["recommendations"]
            
            # Show success message
            st.success("Resume processed successfully!")
            
            # --- Analysis UI Layout ---
            
            # Top metrics: ATS Score and Strength
            col1, col2 = st.columns(2)
            with col1:
                render_metric_card("ATS Score", f"{score} / 100", "🎯")
                st.progress(score, text=f"Score: {score}/100")
            with col2:
                # Use emoji based on strength
                strength_emoji = "🔥" if strength == "Excellent" else "💪" if strength == "Good" else "📊" if strength == "Average" else "⚠️"
                render_metric_card("Resume Strength", strength, strength_emoji)
            
            st.markdown("---")
            
            # Details sections using tabs
            tab1, tab2, tab3, tab4, tab5 = st.tabs(["Extract Information", "Skill Analysis", "Recommendations", "AI Deep Analysis", "Interview Prep"])
            
            with tab1:
                st.subheader("Extracted Text Snippet")
                with st.expander("Show raw text"):
                    st.text(extracted_text[:1500] + "..." if len(extracted_text) > 1500 else extracted_text)
                    
            with tab2:
                st.subheader("Skill Matching")
                col_skill1, col_skill2 = st.columns(2)
                with col_skill1:
                    st.markdown("### Found Skills")
                    if found_skills:
                        for skill in found_skills:
                            st.markdown(f"- ✅ {skill}")
                    else:
                        st.markdown("- No key skills found.")
                with col_skill2:
                    st.markdown(f"### Missing Skills for {job_role}")
                    if missing_skills:
                        for skill in missing_skills:
                            st.markdown(f"- ❌ {skill}")
                    else:
                        st.markdown("- 🎉 You have all the expected core skills!")
                    
            with tab3:
                st.subheader("Actionable Tips")
                for rec in recommendations:
                    if "Great job" in rec or "Good start" in rec:
                        st.success(rec)
                    elif "missing many core keywords" in rec:
                        st.error(rec)
                    else:
                        st.info(rec)
                
                # Add some general static tips
                st.markdown("---")
                st.markdown("### General ATS Best Practices")
                st.markdown("- Use a simple, clean layout without tables or complex graphics.")
                st.markdown("- Ensure your section headers are standard (e.g., 'Experience', 'Education', 'Skills').")
                st.markdown("- Save and upload your resume as a PDF to preserve formatting, but ensure it is text-selectable.")
                
            with tab4:
                st.subheader("🤖 Deep AI Resume Analysis")
                st.markdown("Use Gemini AI to get a detailed section-wise breakdown, formatting review, and rewritten bullet points.")
                if st.button("Run Deep AI Analysis", type="primary"):
                    placeholder = st.empty()
                    with placeholder.container():
                        render_skeleton_loader()
                    detailed_result = analyze_resume_detailed(extracted_text, job_role, OPENROUTER_API_KEY)
                    placeholder.empty()
                    st.markdown("---")
                    st.markdown(detailed_result)
                            
            with tab5:
                st.subheader("🎯 Interview Preparation")
                st.markdown("Generate tailored interview questions based on your resume and the selected role.")
                if st.button("Generate Interview Questions", type="primary"):
                    placeholder = st.empty()
                    with placeholder.container():
                        render_skeleton_loader()
                    questions_result = generate_interview_questions(extracted_text, job_role, OPENROUTER_API_KEY)
                    placeholder.empty()
                    st.markdown("---")
                    st.markdown(questions_result)
                            
    else:
        st.info("Please upload a resume to begin the analysis.")

def render_comparison_page(job_role):
    """Renders the resume comparison page."""
    st.title(f"⚖️ Resume Comparison for {job_role}")
    st.markdown("Upload two resumes to see which one is a better fit for the selected job role using AI.")
        
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Resume 1")
        file1 = st.file_uploader("Upload first resume", type=["pdf", "docx"], key="res1")
    with col2:
        st.subheader("Resume 2")
        file2 = st.file_uploader("Upload second resume", type=["pdf", "docx"], key="res2")
        
    if file1 and file2:
        if st.button("Compare Resumes", type="primary"):
            placeholder = st.empty()
            with placeholder.container():
                render_skeleton_loader()
            text1 = extract_text(file1)
            text2 = extract_text(file2)
            
            if text1 and text2:
                result = compare_resumes(text1, text2, job_role, OPENROUTER_API_KEY)
                st.session_state.comparison_results = result
                placeholder.empty()
                st.markdown("---")
                st.markdown("### Comparison Results")
                st.markdown(result)
            else:
                st.error("Failed to extract text from one or both resumes.")

def render_optimizer_page():
    """Renders the Resume Optimizer page."""
    st.title("✨ Expert ATS Resume Optimizer")
    st.markdown("Upload your resume and paste the target **Job Description** to get a tailored, ATS-optimized rewrite.")
        
    col1, col2 = st.columns([1, 1])
    with col1:
        st.subheader("Your Resume")
        # Check if we already have extracted text
        pre_loaded_text = st.session_state.get("extracted_text", "")
        resume_file = st.file_uploader("Upload your current resume", type=["pdf", "docx"])
        
        if pre_loaded_text and not resume_file:
            st.info("Using resume data from previous analysis. You can upload a new one to override.")
            
    with col2:
        st.subheader("Target Job Description")
        job_description = st.text_area("Paste the full job description here:", height=150)
        
    if (resume_file or pre_loaded_text) and job_description:
        if st.button("Optimize Resume", type="primary"):
            placeholder = st.empty()
            with placeholder.container():
                render_skeleton_loader()
            
            if resume_file:
                resume_text = extract_text(resume_file)
            else:
                resume_text = pre_loaded_text
            if resume_text:
                result = optimize_resume(resume_text, job_description, OPENROUTER_API_KEY)
                st.session_state.optimization_results = result
                placeholder.empty()
                st.markdown("---")
                st.markdown("### 🚀 Optimized Resume & Analysis")
                st.markdown(result)
            else:
                placeholder.empty()
                st.error("Failed to extract text from your resume.")

def main():
    # Initialize session state variables
    if "page" not in st.session_state:
        st.session_state.page = "Dashboard"
    if "job_role" not in st.session_state:
        st.session_state.job_role = "Data Analyst"
    if "analysis_results" not in st.session_state:
        st.session_state.analysis_results = None
    if "comparison_results" not in st.session_state:
        st.session_state.comparison_results = None
        
    # Render Sidebar and get current page + job role
    page, job_role = render_sidebar()
    st.session_state.job_role = job_role
    if page == "Dashboard":
        render_dashboard_page()
    elif page == "Resume Analysis":
        render_analysis_page(job_role)
    elif page == "Resume Comparison":
        render_comparison_page(job_role)
    elif page == "Resume Optimizer":
        render_optimizer_page()

if __name__ == "__main__":
    main()
