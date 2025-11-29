# INTELLIGENT CUSTOMER DASHBOARD PREDICTOR

**A Full-Stack Machine Learning Application for Customer Segmentation and Churn Prediction.**

This project mimics a real-world enterprise software environment. It ingests raw transaction data from a MySQL database, processes it using an ETL pipeline, groups customers using Unsupervised Learning (K-Means), and predicts churn risk using Supervised Learning (Random Forest). The final output is served via an interactive Streamlit dashboard.

**Note:** For this project, I used a dataset from a local MySQL database. The dataset contains customer transaction data, including customer ID, transaction date, and total amount. The data was generated using a library called Faker (generate_data.py).

---

## Key Features

* **RFM Analysis & Segmentation:** Automates the calculation of Recency, Frequency, and Monetary value to cluster customers into "Whales," "Loyalists," and "At-Risk" groups. Refer to "Cuester Analysis" page in the app for more details.  
* **AI Churn Prediction:** A Random Forest Classifier trained to predict the probability of a specific customer leaving the business. Refer to "Churn Predictor" page in the app for more details.
* **Interactive CRM Dashboard:** A Streamlit interface allowing non-technical users to visualize segments in 3D and run "What-If" prediction scenarios on individual customers.

---

## Tech Stack

* **Language:** Python 3.10+
* **Database:** MySQL
* **Data Generation:** Faker
* **Data Engineering:** Pandas, SQLAlchemy, MySQL-Connector
* **Machine Learning:** Scikit-Learn (K-Means, Random Forest)
* **Visualization:** Plotly Express
* **Frontend:** Streamlit
* **Security:** Python-Dotenv


---

## Author
Jose Piedrahita Master's Student in Business Information Systems (BIS) Focus: Data Analytics & Enterprise Architecture

