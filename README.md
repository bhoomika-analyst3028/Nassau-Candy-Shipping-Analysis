# 🍫 Nassau Candy Distributor – Factory -to- Customer Shipping Route Efficiency Analysis

## 📌 Project Overview
This project focuses on analyzing sales performance, shipping operations, factory-to-customer distances, and delivery efficiency for Nassau Candy Distributor.

An interactive dashboard was developed using Python and Streamlit to explore business performance and shipping patterns through visualizations and key performance indicators (KPIs).

## 🎯 Project Objectives
- Analyze overall sales and gross profit.
- Understand order distribution across shipping modes.
- Evaluate assumed shipping lead times.
- Analyze factory-wise average customer distances.
- Identify delayed shipments.
- Explore factory-to-customer geographic patterns.
- Present insights through an interactive dashboard.

## 🛠️ Tools & Technologies
- Python
- Pandas
- Plotly
- Streamlit
- Excel
- GitHub

## 🌐 Live Dashboard

Explore the interactive Nassau Candy Shipping Analysis Dashboard:

[Click Here to View Live Dashboard](https://rekhpre5dyyjrvu5mk9q55.streamlit.app/)

---

---

## 📄 Research Paper

The research paper presents the complete project documentation, including the objectives, dataset description, methodology, exploratory analysis, findings, business insights, and recommendations.

📥 **[Click Here to View Research Paper (PDF)](https://drive.google.com/file/d/1c-koi6-FnkQzqorkglKsag_ZjENCZ9Bh/view?usp=sharing)**

---

---
## 📊 Dashboard Features
- Interactive business performance KPIs.
- Region-wise sales analysis.
- Orders by shipping mode.
- Shipping status analysis.
- Average assumed lead time by shipping mode.
- Factory-wise average customer distance.
- Geographic customer and factory analysis.
- Sankey diagram for shipping flow.
- Interactive filters for Region, Factory, Ship Mode, and Year.

## 📐 Methodology
- Shipping lead times are assigned based on project assumptions:
  - Same Day: 0 days
  - First Class: 1 day
  - Second Class: 2 days
  - Standard Class: 2 days
- Orders with a lead time of more than 3 days are classified as delayed.
- A lead time of 3 days is classified as within the acceptable limit.
- Distances are calculated using the Haversine formula (straight-line geographic estimates).
- Route scores represent relative distance-based scores, not actual business efficiency.

## 📁 Project Structure
```text
Nassau_Candy_Shipping_Analysis/
│
├── Analysis/
├── Dashboard/
├── Data_Cleaning/
├── Dataset/
├── Report
└── README.md
```

## 🚀 How to Run the Project

1. Clone or download this repository.
2. Install the required libraries:

```bash
pip install pandas streamlit plotly
```

3. Run the dashboard from the project root folder:

```bash
python -m streamlit run Dashboard/app.py
```

## 💡 Project Learning Outcomes
- Data cleaning and preprocessing.
- Exploratory Data Analysis (EDA).
- Data visualization using Plotly.
- Interactive dashboard development.
- Shipping and distance-based analysis.
- Presenting business information through KPIs.

## 👩‍💻 Author
**Bhoomika Mahato**

B.Tech – Computer Science and Engineering

Skills: Excel | SQL | Python | Power BI | Data Analytics

