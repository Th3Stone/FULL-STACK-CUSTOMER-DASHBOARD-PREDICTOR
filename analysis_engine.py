import pandas as pd
from datetime import datetime
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import mysql.connector
import dotenv
import os
import mysql.connector as Error

dotenv.load_dotenv()

#HOW CAN WE GROUP OUR COSUMERS?

def run_segmentation():
    try:
        # Connect to the database
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        
        if conn.is_connected():
            print('Connected to DATABASE')

        # Load the data
        query = "SELECT id_customer, transaction_date, total_amount FROM transactions"
        df = pd.read_sql(query, conn)

        if df.empty:
            print("No data found in the database.")
        else:
            print("Data loaded successfully.")

    except Error as e:
        print(f"Error connecting to MySQL: {e}")
    finally:
        if conn and conn.is_connected():
            conn.close()
            print('Connection closed.')

    #RFM
    df['transaction_date'] = pd.to_datetime(df['transaction_date'])
    print('calculating RFM Values...')

    target_date = df['transaction_date'].max()

    rfm = df.groupby('id_customer').agg({
        'transaction_date': lambda x: (target_date - x.max()).days, #recurency
        'id_customer': 'count', #frequency
        'total_amount': 'sum' #monetary
    })

    rfm.rename(columns={
        'transaction_date': 'recency',
        'id_customer': 'frequency',
        'total_amount': 'monetary'
    }, inplace=True)   
    print(rfm.head())

    #Standardization
    scaler = StandardScaler()
    rfm_scaled = scaler.fit_transform(rfm)
    rfm_scaled = pd.DataFrame(rfm_scaled, columns=rfm.columns)
    
    #KMeans
    kmeans = KMeans(n_clusters=4, random_state=42)
    rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)

    cluster_summery = rfm.groupby('Cluster').mean().round(2)
    print('Cluster Summery: (Groups Identification)')
    print(cluster_summery)

    #Saving the results
    rfm.to_csv('customer_segments.csv')
    print("\n Analysis complete. Data saved to 'customer_segments.csv'.")
    
    
if __name__ == '__main__':
    run_segmentation()
