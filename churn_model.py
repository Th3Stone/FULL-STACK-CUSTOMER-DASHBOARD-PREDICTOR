import pandas as pd
import datetime as dt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import mysql.connector
import dotenv
import os
import mysql.connector as Error


dotenv.load_dotenv()
print(os.getenv("DB_HOST"))

def build_churn_model():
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
        else:
            print('Failed to connect to DATABASE')
        # Load the data
        query = """
        SELECT 
            c.id_customer, 
            c.age,
            t.transaction_date, 
            t.total_amount 
        FROM customers c
        JOIN transactions t ON c.id_customer = t.id_customer
        """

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

    df['transaction_date'] = pd.to_datetime(df['transaction_date'])
    target_date = dt.datetime.now()

    data = df.groupby('id_customer').agg({
        'transaction_date': lambda x: (target_date - x.max()).days, #recency
        'id_customer': 'count', #frequency
        'total_amount': 'sum', #monetary
        'age': 'max' #age
    })

    data.rename(columns={
        'transaction_date': 'recency',
        'id_customer': 'frequency',
        'total_amount': 'monetary',
        'age': 'age'
    }, inplace=True)
    
    print(data.head())

    churn_placehold = 90
    data['is_churned'] = data['recency'].apply(lambda x: 1 if x > churn_placehold else 0)
    
    #Check data balance
    print(f"Data Stats: {data['is_churned'].value_counts(normalize=True)}")

    #train
    X = data[['frequency', 'monetary', 'age']]
    y = data['is_churned']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"Model Accuracy: {accuracy:.2f}")
    print(f"classification_report: ", classification_report(y_test, predictions))
    
    joblib.dump(model, 'churn_model.plk')
    print("Model saved successfully.")


    
if __name__ == "__main__":
    build_churn_model()

    