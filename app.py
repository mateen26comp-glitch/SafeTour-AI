import streamlit as st
import pandas as pd
import plotly.express as px
import pydeck as pdk
import datetime
import random

# Page configuration
st.set_page_config(
    page_title="SafeTour AI - Tourist Safety Ecosystem",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
    <style>
    .stApp {
        background-color: #0f172a;
        color: #f8fafc;
    }
    .main-header {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        padding: 1.5rem 2rem;
        border-radius: 12px;
        border: 1px solid #334155;
        margin-bottom: 1.5rem;
    }
    div.stButton > button[kind="primary"] {
        background-color: #dc2626 !important;
        border-color: #ef4444 !important;
        color: white !important;
        font-weight: 800 !important;
        font-size: 1.1rem !important;
        padding: 0.7rem 1.5rem !important;
        border-radius: 8px !important;
    }
    .badge-safe {
        background-color: rgba(22, 163, 74, 0.2);
        color: #4ade80;
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 600;
        border: 1px solid #16a34a;
    }
    .badge-warning {
        background-color: rgba(217, 119, 6, 0.2);
        color: #fbbf24;
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 600;
        border: 1px solid #d97706;
    }
    .badge-danger {
        background-color: rgba(220, 38, 38, 0.2);
        color: #f87171;
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 600;
        border: 1px solid #dc2626;
    }
    </style>
""", unsafe_allow_html=True)

# State Management
if 'incidents' not in st.session_state:
    st.session_state.incidents = [
        {
            "id": "INC-801",
            "tourist": "Rahul Sharma",
            "category": "Lost Belonging",
            "priority": "Medium",
            "location": "Red Fort, Delhi",
            "lat": 28.6562,
            "lon": 77.2410,
            "time": "10:15 AM",
            "status": "In Review",
            "description": "Lost wallet containing identity cards near Gate 3."
        },
        {
            "id": "INC-802",
            "tourist": "Emma Watson",
            "category": "Medical Assistance",
            "priority": "High",
            "location": "Connaught Place, Delhi",
            "lat": 28.6304,
            "lon": 77.2177,
            "time": "11:30 AM",
            "status": "Dispatched",
            "description": "Dehydration and heat exhaustion, required ambulance."
        }
    ]

if 'broadcasts' not in st.session_state:
    st.session_state.broadcasts = [
        {"time": "09:00 AM", "zone": "Old Delhi District", "message": "High crowd density warning near Chandni Chowk."}
    ]

if 'user_profile' not in st.session_state:
    st.session_state.user_profile = {
        "name": "Alex Mercer",
        "passport": "P-98421049",
        "verified": True,
        "emergency_contact": "+1 (555) 234-5678",
        "group_id": "GRP-DELHI-2026",
        "lang": "English"
    }

# Navigation
with st.sidebar:
    st.title("🛡️ SafeTour AI")
    st.caption("Tourist Safety & Assistance Ecosystem")
    st.markdown("---")
    
    app_mode = st.radio(
        "Navigation Portal:",
        ["📱 Tourist Mobile Hub", "🏛️ Authority Dashboard", "📊 Analytics & Audit"]
    )
    st.markdown("---")
    st.metric(label="Active Monitored Tourists", value="1,845", delta="+12%")
    st.metric(label="Safe-Zones Active", value="24 Zones")

# 1. Tourist Hub
if app_mode == "📱 Tourist Mobile Hub":
    st.markdown("""
        <div class="main-header">
            <h2>📱 Tourist Mobile Interface</h2>
            <p>Smart safety tools, real-time geofence tracking, and direct emergency dispatch.</p>
        </div>
    """, unsafe_allow_html=True)
    
    sos_col1, sos_col2 = st.columns([3, 1])
    with sos_col1:
        st.info("📍 **Current Safe-Zone:** Connaught Place, New Delhi (Safe Zone) | Geofence Boundary: Active")
    with sos_col2:
        if st.button("🚨 TRIGGER SOS EMERGENCY", type="primary", use_container_width=True):
            new_sos = {
                "id": f"SOS-{random.randint(900,999)}",
                "tourist": st.session_state.user_profile["name"],
                "category": "DIRECT SOS EMERGENCY",
                "priority": "CRITICAL",
                "location": "Connaught Place, Delhi",
                "lat": 28.6304 + random.uniform(-0.005, 0.005),
                "lon": 77.2177 + random.uniform(-0.005, 0.005),
                "time": datetime.datetime.now().strftime("%I:%M %p"),
                "status": "Dispatched",
                "description": "Panic SOS alert triggered via Tourist Interface."
            }
            st.session_state.incidents.insert(0, new_sos)
            st.error("🚨 EMERGENCY SIGNAL SENT! Authorities and nearby units notified.")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "👤 Digital ID", 
        "🗺️ Discovery & Map", 
        "🤖 Multilingual AI", 
        "📝 Report Incident", 
        "👥 Group Tracker"
    ])
    
    with tab1:
        st.subheader("Verified Tourist Profile")
        c1, c2 = st.columns(2)
        with c1:
            st.text_input("Full Name", value=st.session_state.user_profile["name"])
            st.text_input("Identity / Passport Number", value=st.session_state.user_profile["passport"])
            st.markdown('**Status:** <span class="badge-safe">Verified Identity ✓</span>', unsafe_allow_html=True)
        with c2:
            st.text_input("Emergency Contact", value=st.session_state.user_profile["emergency_contact"])
            st.text_input("Group Code", value=st.session_state.user_profile["group_id"])
            st.selectbox("Language Support", ["English", "Hindi (हिंदी)", "Spanish (Español)", "French (Français)"])
        st.button("Update Profile")
        
    with tab2:
        st.subheader("Geofence & Emergency Services Discovery")
        map_col, info_col = st.columns([2, 1])
        with map_col:
            map_data = pd.DataFrame([
                {"name": "Tourist (You)", "lat": 28.6304, "lon": 77.2177, "color": "#2563eb", "radius": 200},
                {"name": "Police Booth", "lat": 28.6320, "lon": 77.2190, "color": "#dc2626", "radius": 100},
                {"name": "Emergency Hospital", "lat": 28.6250, "lon": 77.2050, "color": "#16a34a", "radius": 100},
                {"name": "Help Desk", "lat": 28.6290, "lon": 77.2150, "color": "#d97706", "radius": 80},
            ])
            st.pydeck_chart(pdk.Deck(
                map_style='mapbox://styles/mapbox/dark-v10',
                initial_view_state=pdk.ViewState(latitude=28.6304, longitude=77.2177, zoom=13.5, pitch=40),
                layers=[
                    pdk.Layer(
                        'ScatterplotLayer',
                        data=map_data,
                        get_position='[lon, lat]',
                        get_color='[37, 99, 235, 160]',
                        get_radius='radius',
                        pickable=True
                    ),
                ],
            ))
        with info_col:
            st.markdown("### 🏥 Nearby Assistance")
            st.write("• **Police Station:** 450m")
            st.write("• **Emergency Hospital:** 1.2 km")
            st.write("• **Tourist Desk:** 300m")
            st.markdown("---")
            st.markdown("### ⚠️ Active Alerts")
            for b in st.session_state.broadcasts:
                st.warning(f"**[{b['time']}] {b['zone']}**: {b['message']}")

    with tab3:
        st.subheader("🤖 Multilingual Safety Assistant")
        query = st.text_input("Ask a question (e.g. 'Nearest pharmacy' or 'Report missing luggage'):")
        if query:
            st.chat_message("user").write(query)
            with st.chat_message("assistant"):
                st.write("🤖 **SafeTour Assistant:** Based on your location at Connaught Place, the nearest verified pharmacy is 250m away. If this is an emergency, click the SOS button above.")

    with tab4:
        st.subheader("📝 Incident & Lost/Found Reporting")
        with st.form("incident_form"):
            r_cat = st.selectbox("Category", ["Lost Belonging", "Harassment / Safety", "Medical Issue", "Travel Fraud"])
            r_loc = st.text_input("Location", value="Connaught Place, Central Delhi")
            r_desc = st.text_area("Incident Details")
            st.file_uploader("Attach Photo / Document (Optional)", type=['png', 'jpg', 'jpeg'])
            if st.form_submit_button("Submit Report"):
                prio = "High" if "Harassment" in r_cat or "Medical" in r_cat else "Medium"
                new_entry = {
                    "id": f"INC-{random.randint(803,999)}",
                    "tourist": st.session_state.user_profile["name"],
                    "category": r_cat,
                    "priority": prio,
                    "location": r_loc,
                    "lat": 28.6304 + random.uniform(-0.003, 0.003),
                    "lon": 77.2177 + random.uniform(-0.003, 0.003),
                    "time": datetime.datetime.now().strftime("%I:%M %p"),
                    "status": "In Review",
                    "description": r_desc
                }
                st.session_state.incidents.insert(0, new_entry)
                st.success(f"Incident #{new_entry['id']} registered! Priority classified as: {prio}.")

    with tab5:
        st.subheader("👥 Group Tracking Dashboard")
        st.write(f"Active Group: **{st.session_state.user_profile['group_id']}**")
        st.table(pd.DataFrame([
            {"Member": "Alex Mercer (You)", "Status": "Safe - Inside Geofence", "Battery": "88%"},
            {"Member": "David Miller", "Status": "Safe - Inside Geofence", "Battery": "64%"},
            {"Member": "Marcus Vance", "Status": "⚠️ Near Boundary Limit", "Battery": "31%"}
        ]))

# 2. Authority Dashboard
elif app_mode == "🏛️ Authority Dashboard":
    st.markdown("""
        <div class="main-header">
            <h2>🏛️ Authority & Operator Command Center</h2>
            <p>Real-time incident response, automated prioritization, and broad safety alerts.</p>
        </div>
    """, unsafe_allow_html=True)
    
    m1, m2, m3 = st.columns(3)
    m1.metric("Active Incidents", len(st.session_state.incidents))
    m2.metric("Critical SOS Alerts", len([i for i in st.session_state.incidents if i['priority'] == 'CRITICAL']))
    m3.metric("Avg Response Time", "3.8 Mins", delta="-12%")
    
    st.markdown("---")
    
    left_feed, right_alert = st.columns([1.8, 1])
    with left_feed:
        st.subheader("🚨 Real-time Incident Feed")
        for inc in st.session_state.incidents:
            badge = "badge-danger" if inc['priority'] in ['CRITICAL', 'High'] else "badge-warning"
            with st.expander(f"[{inc['id']}] {inc['category']} - {inc['tourist']} ({inc['time']})"):
                st.markdown(f"**Priority:** <span class='{badge}'>{inc['priority']}</span> | **Status:** `{inc['status']}`", unsafe_allow_html=True)
                st.write(f"**Location:** {inc['location']}")
                st.write(f"**Details:** {inc['description']}")
                
                ac1, ac2 = st.columns(2)
                if ac1.button("🚑 Dispatch Unit", key=f"disp_{inc['id']}"):
                    inc['status'] = "Dispatched"
                    st.rerun()
                if ac2.button("✅ Resolve", key=f"res_{inc['id']}"):
                    inc['status'] = "Resolved"
                    st.rerun()

    with right_alert:
        st.subheader("📢 Broadcast Geofence Alert")
        with st.form("broadcast_form"):
            b_zone = st.selectbox("Select Zone", ["All Tourist Areas", "Old Delhi", "Connaught Place"])
            b_text = st.text_area("Alert Message")
            if st.form_submit_button("Broadcast to Users"):
                st.session_state.broadcasts.insert(0, {
                    "time": datetime.datetime.now().strftime("%I:%M %p"),
                    "zone": b_zone,
                    "message": b_text
                })
                st.success("Broadcast sent!")

# 3. Analytics & Audit
elif app_mode == "📊 Analytics & Audit":
    st.markdown("""
        <div class="main-header">
            <h2>📊 Post-Incident Analytics & Audit Logs</h2>
            <p>Categorization statistics and audit compliance data.</p>
        </div>
    """, unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    df_chart = pd.DataFrame(st.session_state.incidents)
    
    with c1:
        st.subheader("Incidents by Category")
        if not df_chart.empty:
            fig_pie = px.pie(df_chart, names="category", template="plotly_dark")
            st.plotly_chart(fig_pie, use_container_width=True)
            
    with c2:
        st.subheader("Priority Distribution")
        if not df_chart.empty:
            fig_bar = px.bar(df_chart, x="priority", color="priority", template="plotly_dark")
            st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown("---")
    st.subheader("📋 System Audit Logs")
    st.dataframe(pd.DataFrame([
        {"Timestamp": "10:15:02", "Action": "Incident Registered", "ID": "INC-801", "Category": "Lost Belonging"},
        {"Timestamp": "11:30:12", "Action": "SOS Triggered", "ID": "INC-802", "Category": "Medical Assistance"},
        {"Timestamp": "11:32:00", "Action": "Emergency Dispatched", "ID": "INC-802", "Category": "Ambulance Unit"}
    ]), use_container_width=True)