🏙️ Hyderabad Urban-Intelligence Platform
An End-to-End Real Estate Analytics & Predictive Modeling Tool
📌 Project Overview
As a Data Analytics enthusiast based in Hyderabad, I developed this platform to transform raw housing data into actionable investment insights. The project bridges the gap between static database management and dynamic web-based visualization.

🛠️ Tech Stack
Language: Python 3.x (PyCharm IDE)

Database: PostgreSQL (pgAdmin 4) for structured data storage.

Libraries: * Pandas for Data Cleaning & ETL.

SQLAlchemy for Database-to-Python connectivity.

Plotly for high-end interactive visualizations.

Scikit-Learn for predictive modeling (Random Forest Regressor).

Interface: Streamlit for building the interactive GUI.

🚀 Key Features
Automated ETL Pipeline: Bypassed local system permission restrictions by building a Python script to move CSV data directly into PostgreSQL.

Market Sentiment Dashboard: Real-time filtering by locality, BHK, and budget with dynamic metric cards.

Price Prediction Engine: A Machine Learning model that estimates property value based on user-defined area (sqft) and BHK.

Interactive Geodata: Visualizing price distribution across Hyderabad's key IT and residential corridors.

📊 Database Schema (Star Schema)
To ensure data integrity, the project uses a relational structure:

fact_listings: Contains core numerical data (Price, Area, BHK).

dim_locations: (Optional improvement) Categorizes Hyderabad neighborhoods for faster querying.

💡 Lessons Learned
Handling SQL Permissions: Learned to solve Errno 13 and COPY FROM permission issues using client-side Python scripts.

Feature Engineering: Calculated "Price per Sqft" to provide a more accurate investment benchmark.

UX for Analytics: Designed the UI to ensure non-technical users can easily find property trends.