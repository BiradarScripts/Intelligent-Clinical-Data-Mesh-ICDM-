import streamlit as st
import plotly.express as px
from data_gen import generate_mock_data
from logic import calculate_dqi, determine_risk_category, check_clean_patient
from agents import AgentManager

# Page Config
st.set_page_config(page_title="ICDM Command Center", layout="wide")

st.title("Intelligent Clinical Data Mesh (ICDM)")
st.markdown("### Real-Time Clinical Trial Intelligence [cite: 1]")

# 1. Data Ingestion & Transformation (Simulating Bronze -> Silver -> Gold) [cite: 26]
site_raw, patient_raw = generate_mock_data()
site_gold = calculate_dqi(site_raw) # Applying DQI Logic
site_gold['Risk_Category'] = site_gold['DQI_Score'].apply(determine_risk_category)

# Apply Clean Patient Logic 
patient_raw['Is_Clean'] = patient_raw.apply(check_clean_patient, axis=1)

# Sidebar Navigation
view_mode = st.sidebar.radio("Select View", ["Executive Control Tower", "Site Risk Monitor", "Patient Drill-Down", "Agentic AI Lab"])

# --- VIEW 1: EXECUTIVE CONTROL TOWER [cite: 71] ---
if view_mode == "Executive Control Tower":
    st.header("Executive Control Tower")
    
    # Global Metrics
    avg_dqi = site_gold['DQI_Score'].mean()
    clean_pct = (patient_raw['Is_Clean'].sum() / len(patient_raw)) * 100
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Global DQI Score", f"{avg_dqi:.1f}", delta_color="normal")
    col2.metric("Clean Patient Ratio", f"{clean_pct:.1f}%", "Ready for Lock")
    col3.metric("Critical Sites", len(site_gold[site_gold['DQI_Score'] < 70]), "Immediate Action Required")
    
    # DQI Global Heatmap [cite: 73]
    st.subheader("Global DQI Heatmap")
    fig = px.bar(site_gold, x='Site_ID', y='DQI_Score', color='Risk_Category', 
                 color_discrete_map={"Excellent (Maintain)": "green", "At Risk (Remote Review)": "orange", "Critical (Immediate Escalation)": "red"})
    st.plotly_chart(fig, use_container_width=True)

# --- VIEW 2: SITE RISK MONITOR (CRA View) [cite: 74] ---
elif view_mode == "Site Risk Monitor":
    st.header("Site Risk Monitor")
    
    # Risk Matrix Graph [cite: 77]
    st.markdown("### Risk Matrix (Safety vs. Operations)")
    
    # Creating Axis data based on PDF definition [cite: 78-80]
    # Y-Axis = Safety (Safety Score), X-Axis = Operations (Timeliness + Completeness)
    site_gold['Ops_Risk'] = (site_gold['Timeliness_Score'] + site_gold['Completeness_Score']) / 2
    
    fig = px.scatter(site_gold, x="Ops_Risk", y="Safety_Score", color="Risk_Category", hover_data=['Site_ID'],
                     labels={"Ops_Risk": "Operational Health (X)", "Safety_Score": "Safety Health (Y)"},
                     title="Site Risk Matrix")
    
    # Add quadrants lines
    fig.add_hline(y=70, line_dash="dot", annotation_text="Safety Threshold")
    fig.add_vline(x=70, line_dash="dot", annotation_text="Ops Threshold")
    
    st.plotly_chart(fig, use_container_width=True)
    st.info("Top-Left Quadrant: Sites with low Operational health but high Safety. Bottom-Right: High Ops, Low Safety.")

# --- VIEW 3: PATIENT DRILL-DOWN (Data Manager View) [cite: 82] ---
elif view_mode == "Patient Drill-Down":
    st.header("Patient Drill-Down")
    
    selected_site = st.selectbox("Select Site", site_gold['Site_ID'].unique())
    filtered_patients = patient_raw[patient_raw['Site_ID'] == selected_site]
    
    # Clean Patient Funnel/Status
    st.dataframe(filtered_patients)
    
    clean_count = filtered_patients['Is_Clean'].sum()
    st.success(f"{clean_count} Patients are 'Clean' (Ready for Lock) [cite: 54]")
    
    if st.button("Show Non-Clean Reasons"):
        issues = filtered_patients[filtered_patients['Is_Clean'] == 0]
        st.write("Issues preventing lock:", issues[['Patient_ID', 'missing_pages', 'open_queries', 'safety_issues']])

# --- VIEW 4: AGENTIC AI LAB  ---
elif view_mode == "Agentic AI Lab":
    st.header("Agentic AI Assistant")
    st.markdown("Powered by LangGraph Simulation")
    
    agent_mgr = AgentManager()
    
    # Interactive Chat Interface
    user_query = st.text_input("Ask the Data Detective or trigger a CRA Co-Pilot task:", "Identify sites with high safety risk")
    
    if st.button("Run Agent"):
        with st.spinner("Agent 'Supervisor' is delegating task..."):
            time.sleep(1.5) # Simulate processing
            response = agent_mgr.run_supervisor(user_query)
            
            st.markdown(f"**Active Agent:** `{response.get('agent')}`")
            st.json(response)
            
            if response.get('agent') == "CRA Co-Pilot":
                st.markdown("### Generated Draft:")
                st.text_area("Email Draft", response.get('content'), height=200)