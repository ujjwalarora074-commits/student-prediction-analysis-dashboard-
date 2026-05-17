import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go

# 1. Page Configuration
st.set_page_config(
    page_title="EduPredict | Executive Analytics",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Premium CSS Injection
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');

    html, body, [class*="css"]  {
        font-family: 'Outfit', sans-serif !important;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .gradient-text {
        background: linear-gradient(90deg, #00d2ff 0%, #4CAF50 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3rem;
    }

    .subtitle {
        color: #888; 
        font-size: 1.2rem; 
        margin-top: -15px;
        margin-bottom: 2rem;
        font-weight: 300;
        letter-spacing: 0.5px;
    }
    
    .section-header {
        font-weight: 600;
        color: #fff;
        margin-top: 1.5rem;
        margin-bottom: 0.5rem;
        font-size: 1.5rem;
        letter-spacing: -0.5px;
        border-bottom: 1px solid #333;
        padding-bottom: 10px;
    }

    .suggestion-card {
        background: rgba(30,30,36,0.7);
        backdrop-filter: blur(10px);
        border-left: 4px solid #00d2ff;
        padding: 1.2rem;
        border-radius: 8px;
        margin-bottom: 0.8rem;
        color: #eee;
        font-size: 1rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2);
    }
    
    .badge-pass {
        background: rgba(0, 230, 118, 0.1);
        color: #00E676;
        padding: 10px 24px;
        border-radius: 30px;
        font-weight: 600;
        font-size: 1.2rem;
        display: inline-block;
        border: 1px solid rgba(0, 230, 118, 0.3);
        box-shadow: 0 0 15px rgba(0,230,118,0.1);
    }
    
    .badge-fail {
        background: rgba(255, 23, 68, 0.1);
        color: #FF1744;
        padding: 10px 24px;
        border-radius: 30px;
        font-weight: 600;
        font-size: 1.2rem;
        display: inline-block;
        border: 1px solid rgba(255, 23, 68, 0.3);
        box-shadow: 0 0 15px rgba(255,23,68,0.1);
    }
    
    .stButton>button {
        background: linear-gradient(90deg, #00d2ff 0%, #3a7bd5 100%);
        border: none;
        box-shadow: 0 4px 15px rgba(0, 210, 255, 0.3);
        transition: all 0.3s ease;
        font-weight: 600;
        letter-spacing: 0.5px;
        color: white;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 210, 255, 0.4);
    }
    
    div[data-testid="stMetric"] {
        background: #1e1e24;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #2a2a30;
    }
    
    /* Login Box CSS */
    .login-container {
        max-width: 450px;
        margin: 50px auto;
        padding: 40px;
        background: rgba(30, 30, 36, 0.8);
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
        border: 1px solid #333;
        text-align: center;
        backdrop-filter: blur(10px);
    }
</style>
""", unsafe_allow_html=True)


# --- Authentication System ---
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

def login():
    st.markdown("<div style='text-align: center; margin-top: 50px;'><span class='gradient-text'>EduPredict</span></div>", unsafe_allow_html=True)
    st.markdown("<div style='text-align: center;'><div class='subtitle'>Secure Expert Portal Access</div></div>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.markdown("<div class='login-container'>", unsafe_allow_html=True)
        st.markdown("### Authentication Required", unsafe_allow_html=True)
        st.write("Use the credentials provided by your IT administrator.")
        
        username = st.text_input("Administrator Username", placeholder="e.g. admin")
        password = st.text_input("Portal Password", type="password", placeholder="e.g. password")
        
        st.write("")
        login_button = st.button("SECURE LOGIN", use_container_width=True)
        
        if login_button:
            if username == "admin" and password == "admin123":
                st.session_state['logged_in'] = True
                st.rerun()
            else:
                st.error("Invalid credentials. Please use admin / admin123")
                
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.info("Demo Credentials - Username: `admin` | Password: `admin123`")

if not st.session_state['logged_in']:
    login()
    st.stop()


# 3. Secure Asset Loader
@st.cache_data
def load_data():
    return pd.read_csv('dataset.csv')

@st.cache_resource
def load_model():
    best_model = joblib.load('best_model.pkl')
    scaler = joblib.load('scaler.pkl')
    target_mapping = joblib.load('target_mapping.pkl')
    feature_importances = pd.read_csv('feature_importances.csv')
    return best_model, scaler, target_mapping, feature_importances

try:
    df = load_data()
    model, scaler, target_mapping, feature_importances = load_model()
except Exception as e:
    st.error(f"System Offline: Required model framework missing. Ensure upstream pipeline completed successfully. ({e})")
    st.stop()


# 4. Executive Header (Main Application)
col_head1, col_head2 = st.columns([4, 1])
with col_head1:
    st.markdown("<div><span class='gradient-text' style='font-size: 2rem;'>EduPredict Intelligence</span></div>", unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>AI-Powered Performance Forecasting & Analytics</div>", unsafe_allow_html=True)
with col_head2:
    st.write("")
    if st.button("Logout", key="logout_btn"):
        st.session_state['logged_in'] = False
        st.rerun()

st.divider()

# 5. Core Application Layout
col_input, col_dashboard = st.columns([1, 2.5], gap="large")

with col_input:
    st.markdown("<div class='section-header'>🎯 Scenario Engine</div>", unsafe_allow_html=True)
    st.markdown("<span style='color:#aaa; font-size:0.9rem;'>Simulate student parameters to forecast outcomes dynamically.</span>", unsafe_allow_html=True)
    st.write("")
    
    with st.container():
        gender = st.selectbox("Demographic Profile", options=['Male', 'Female'])
        attendance = st.slider("Class Attendance Vol. (%)", min_value=0, max_value=100, value=75)
        study_hours = st.slider("Dedicated Study (Hrs/Week)", min_value=0, max_value=40, value=20)
        internal_marks = st.number_input("Internal Assessment (Max 30)", min_value=0, max_value=30, value=15)
        assignment_scores = st.number_input("Assignment Aggregate (Max 20)", min_value=0, max_value=20, value=10)
        final_exam_marks = st.number_input("Projected Final Exam (Max 50)", min_value=0, max_value=50, value=25)
        
        st.write("")
        trigger_prediction = st.button("EXECUTE FORECAST", type="primary", use_container_width=True)

with col_dashboard:
    if trigger_prediction:
        # Pre-process Input Pipeline
        gender_encoded = 0 if gender == 'Female' else 1
        user_data = pd.DataFrame({
            'Gender': [gender_encoded],
            'Attendance': [attendance],
            'Study_Hours': [study_hours],
            'Internal_Marks': [internal_marks],
            'Assignment_Scores': [assignment_scores],
            'Final_Exam_Marks': [final_exam_marks]
        })
        user_data_scaled = scaler.transform(user_data)
        
        # Inference Generation
        prediction_encoded = model.predict(user_data_scaled)[0]
        prediction_label = target_mapping.get(prediction_encoded, "Unknown")
        
        confidence = "--"
        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(user_data_scaled)[0]
            confidence = f"{np.max(probs)*100:.1f}%"

        st.markdown("<div class='section-header'>📊 Live Evaluation Matrix</div>", unsafe_allow_html=True)
        
        # High-value Executive Metrics
        m_col1, m_col2, m_col3 = st.columns(3)
        with m_col1:
            st.metric(label="Predicted Final Status", value=prediction_label)
        with m_col2:
            conf_delta = "Optimal" if confidence != "--" and float(confidence.strip('%')) > 80 else "Marginal"
            st.metric(label="Model Confidence Score", value=confidence, delta=conf_delta, delta_color="normal")
        with m_col3:
            total_projected = internal_marks + assignment_scores + final_exam_marks
            st.metric(label="Cumulative Score Proj.", value=f"{total_projected}/100 points")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Status Alert Box
        if prediction_label == "Pass":
            st.markdown(f"<div style='text-align:center; padding: 2rem; background: #1a1a20; border-radius: 10px;'><span class='badge-pass'>✨ APPROVED TRAJECTORY</span><p style='color:#bbb; margin-top:15px; font-size:1.1rem;'>This profile strictly adheres to historical parameters of successful candidates.</p></div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='text-align:center; padding: 2rem; background: #1a1a20; border-radius: 10px;'><span class='badge-fail'>⚠️ ELEVATED AT-RISK TRAJECTORY</span><p style='color:#bbb; margin-top:15px; font-size:1.1rem;'>Immediate intervention is required to realign performance vectors with passing models.</p></div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        
        # Expert Strategic Guidance
        st.markdown("<div class='section-header'>💡 Algorithmic Interventions</div>", unsafe_allow_html=True)
        suggestions = []
        if attendance < 75:
            suggestions.append("<b>Attendance Deficit:</b> Realize immediate remediation. Attendance &lt; 75% indicates a structural drop in contact hours detrimental to retaining core curriculum.")
        if study_hours < 20:
            suggestions.append("<b>Sub-Optimal Study Volume:</b> Capacity falls below the safe baseline of 20 hrs/week. Enforce mandated self-study blocks immediately.")
        if internal_marks < 15:
            suggestions.append("<b>Assessment Vulnerability:</b> Low continuous evaluation scoring eliminates the required safety buffer for final examination clearance.")
        
        if not suggestions:
            st.markdown("<div class='suggestion-card' style='border-left-color: #00E676;'>✅ <b>Optimal Engagement Confirmed:</b> All monitored metrics currently conform to or exceed baseline passing limits. Retain current operational pace.</div>", unsafe_allow_html=True)
        else:
            for s in suggestions:
                st.markdown(f"<div class='suggestion-card'>🚨 {s}</div>", unsafe_allow_html=True)
                
    else:
        # Default State: Macro Analytics View
        st.markdown("<div class='section-header'>📈 Enterprise Meta-Analytics</div>", unsafe_allow_html=True)
        st.markdown("<span style='color:#bbb; font-size:0.9rem;'>Macroscopic pattern recognition across aggregated student sets (n=1000)</span>", unsafe_allow_html=True)
        
        dash_col1, dash_col2 = st.columns(2)
        
        with dash_col1:
            fig = px.scatter(df, x="Attendance", y="Final_Exam_Marks", color="Performance",
                             color_discrete_map={"Pass": "#00E676", "Fail": "#FF1744"},
                             title="Execution Efficiency against Cohort Attendance",
                             template="plotly_dark", opacity=0.7)
            fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                              margin=dict(l=20, r=20, t=50, b=20),
                              font=dict(family="Outfit", size=14))
            st.plotly_chart(fig, use_container_width=True)
            
        with dash_col2:
            # Polished Bar Chart using Plotly
            top_features = feature_importances.head(5)
            fig_bar = px.bar(top_features, 
                             x="Importance", y="Feature", orientation='h',
                             color="Importance",
                             color_continuous_scale="Tealgrn",
                             title="Algorithmic Feature Weighting",
                             template="plotly_dark")
            fig_bar.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                                  yaxis={'categoryorder':'total ascending'},
                                  margin=dict(l=20, r=20, t=50, b=20),
                                  coloraxis_showscale=False,
                                  font=dict(family="Outfit", size=14))
            st.plotly_chart(fig_bar, use_container_width=True)
            
        st.markdown("<hr style='border-color: #333;'>", unsafe_allow_html=True)
        
        fig_box = px.box(df, x="Performance", y="Study_Hours", color="Performance",
                         color_discrete_map={"Pass": "#00E676", "Fail": "#FF1744"},
                         title="Volume Analysis: Weekly Study Correlated with Outcomes",
                         template="plotly_dark")
        fig_box.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                              margin=dict(l=20, r=20, t=50, b=20),
                              font=dict(family="Outfit", size=14))
        st.plotly_chart(fig_box, use_container_width=True)
