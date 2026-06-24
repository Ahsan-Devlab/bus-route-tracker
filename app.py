import streamlit as st
import pandas as pd
from sklearn.cluster import DBSCAN

st.set_page_config(page_title="Bus Route Tracker", page_icon="🚌", layout="wide")
st.title("🚌 Campus Bus Route Tracker")
st.write("Using DBSCAN to automatically detect GPS tracking anomalies and wrong turns.")

@st.cache_data
def load_and_analyze_data(eps_value):
    df = pd.read_csv('bus_routes.csv')
    
    #DBSCAN clustering
    #eps defines the maximum distance or radius around a data point to look for neighboring points
    model = DBSCAN(eps=eps_value, min_samples=3)
    df['cluster'] = model.fit_predict(df[['lat', 'lon']])
    
    # Map colors: -1 (Anomaly) gets Red, all normal clusters get Green
    df['color'] = df['cluster'].apply(lambda x: '#FF0000' if x == -1 else '#00FF00')
    
    return df


st.sidebar.header("Radar Sensitivity")
# Lower eps = more strict (flags more anomalies)
user_eps = st.sidebar.slider("DBSCAN Epsilon (Radius)", min_value=0.001, max_value=0.050, value=0.005, format="%.3f")

df = load_and_analyze_data(user_eps)

#Count anomalies
anomalies = df[df['cluster'] == -1]
normal_points = df[df['cluster'] != -1]

col1, col2 = st.columns(2)
col1.metric("Normal Route Pings (🟢)", len(normal_points))
col2.metric("Anomalies / Wrong Turns (🔴)", len(anomalies))


if len(anomalies) > 0:
    st.error(f"🚨 ALERT: {len(anomalies)} off-route GPS pings detected!")
else:
    st.success("✅ All buses are on their designated routes.")

st.subheader("Live GPS Tracking Map")
st.map(df, latitude='lat', longitude='lon', color='color', size=50)