# 🚌 Campus Bus Route Tracker

A machine learning web application that tracks university bus GPS coordinates and automatically flags anomalies (wrong turns or tracker glitches) using Unsupervised Outlier Detection.

🔗 **Live App Demo:** [Bus Route Tracker](https://ml-project10-bus-route-tracker.streamlit.app/)

## 🧠 Concepts Covered
* **DBSCAN:** Implementing Density-Based Spatial Clustering to group coordinates that form continuous physical routes.
* **Outlier Detection:** Utilizing DBSCAN's inherent noise-detection parameter (`-1` labels) to isolate standalone coordinates that do not belong to the primary density clusters.
* **Geospatial Visualization:** Plotting latitude and longitude dynamically onto an interactive map using Streamlit's native mapping components.

## 🛠️ Tech Stack
* **Language:** Python
* **ML Libraries:** Scikit-Learn
* **Data Processing:** Pandas
* **Deployment & UI:** Streamlit