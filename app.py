import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

st.set_page_config(page_title="ICDP", layout="wide", page_icon=":tada:")

@st.cache_data
def load_data():
    try:
        df = pd.read_csv('customer_segments.csv')
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return pd.DataFrame()

@st._cache_resource
def load_model():
    try:
        model = joblib.load('churn_model.plk')
        return model
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None

customer_data = load_data()
model = load_model()


#navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard Overview", "Cluster Analysis", "Churn Predictor"])
st.sidebar.markdown('------')
st.sidebar.info('Project Created by Jose Piedrahita')

#Page 1: dashboard overview
if page == "Dashboard Overview":
    st.title("Dashboard Overview")
    st.markdown('Metrics on customer health and revenue.')

    if not customer_data.empty:
        col1, col2, col3 = st.columns(3)

        total_sales = customer_data['monetary'].sum()
        avg_spend = customer_data['monetary'].mean()
        total_customers = customer_data['id_customer'].nunique()

        with col1:
            st.metric("Total Revenue", f"${total_sales:,.2f}")
        with col2:
            st.metric("Avg Spend per Customer", f"${avg_spend:,.2f}")
        with col3:
            st.metric("Active Customers", total_customers)

        st.markdown("----")

        #chart distribution of customers bt Cluster

        cluster_counts = customer_data['Cluster'].value_counts().reset_index()
        cluster_counts.columns = ['Cluster', 'Count']
        
        fig = px.bar(cluster_counts, x='Cluster', y='Count', color='Cluster', title='How many customers are in each group?')
        st.plotly_chart(fig, use_container_width=True)

# Page 2: Cluster Analysis (Unsupervised Learning)
elif page == 'Cluster Analysis':
    st.title('Customer Segmentation (Made with ML Model)')
    st.markdown('Explore the characteristics of each customer group. Groups of customers divided based on buying behavior')

    if not customer_data.empty:

        st.sidebar.header("Plot Settings")
        
        options = ['recency', 'frequency', 'monetary']
        
        x_axis = st.sidebar.selectbox("X Axis", options, index=0)
        y_axis = st.sidebar.selectbox("Y Axis", options, index=2)

        
        customer_data['Cluster'] = customer_data['Cluster'].astype(str)

        fig = px.scatter(
            customer_data, 
            x=x_axis, 
            y=y_axis, 
            color='Cluster',      
            size='monetary',     
            hover_data=['id_customer'], 
            title=f"Segmentation View: {x_axis} vs {y_axis}"
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
            **How to Interpret this Chart:**
            * **Dot:** Every dot represents one specific customer.
            * **Color:** Customers with the same color share similar buying patterns (AI Groups).
            * **Size:** The bigger the dot, the more money (**Monetary**) they have spent. Big dots = WHALES.

            **Key Relationships:**
            * **Recency vs. Frequency:** * *Recency* = Days since last purchase. (Lower is better).
                * *Frequency* = Total number of orders. (Higher is better).
                * **Insight:** High Recency + Low Frequency = **High Churn Risk** (They stopped buying).
            * **Monetary vs. Frequency:** * *Monetary* = Total money spent. (Higher is better).
                * **Insight:** High Monetary + High Frequency = **Loyal VIPs** (Least likely to churn).
            * **Monetary vs. Recency:** * **Insight:** If a customer has High Monetary but High Recency, they are a **"Lost Whale"** (A valuable customer who stopped buying). You should target them immediately!
            """)
    else: 
        st.error("No data available for analysis.")



# Page 3: Churn Prediction (Supervised Learning)

elif page == "Churn Predictor":
    st.title("AI Churn Prediction")
    st.markdown('Will this customer type leave? Predict which customers are likely to LEAVE based on their behavior.')
    st.markdown('Select a Customer and fill his buying behavior to predict if he will leave or not.')

    if model and not customer_data.empty:
        
        customer_ids = customer_data['id_customer'].unique()
        
        selected_id = st.selectbox("Select Customer ID:", customer_ids)
        
        selected_row = customer_data[customer_data['id_customer'] == selected_id].iloc[0]
        
      
        current_freq = selected_row['frequency']
        current_mon = selected_row['monetary']
        
        st.info(f"✅ Loaded data for Customer {selected_id}")

        with st.form("prediction_form"):
            st.subheader("Customer Details")
            
            c1, c2, c3 = st.columns(3)
            with c1:
                frequency = st.number_input("Frequency (Total Orders)", min_value=1, value=int(current_freq))
            with c2:
                monetary = st.number_input("Monetary (Total Spent)", min_value=0.0, value=float(current_mon))
            with c3:
                # Since 'Age' isn't in your CSV, we default to 30. 
                # (To fix this properly, you'd need to add Age to your CSV generation script)
                age = st.number_input("Customer Age", min_value=18, max_value=100, value=30)
            
            submitted = st.form_submit_button("Predict Churn Risk")

        if submitted:
            
            input_data = pd.DataFrame({
                'frequency': [frequency],
                'monetary': [monetary],
                'age': [age]
            })

          
            prediction = model.predict(input_data)[0]
            probability = model.predict_proba(input_data)[0][1] # Probability of being class 1 (Churn)

            st.markdown("---")
            if prediction == 1:
                st.error(f"HIGH RISK! Customer {selected_id} has a **{probability:.1%}** chance of churning.")
                st.markdown("Recommendation:")
                st.markdown(f"This customer has spent **${monetary}**. Consider sending a personalized email immediately.")
            else:
                st.success(f"SAFE. Customer {selected_id} has a **{probability:.1%}** chance of churning.")
    
    else:
        st.error("Model or Data not found. Please check your files.")