import mysql.connector
from faker import Faker
import random
from datetime import datetime, timedelta
import os
import dotenv


dotenv.load_dotenv()
fake = Faker()


def generate_data():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        cursor = connection.cursor()
        print('Conected to DATABASE')

        customers_data = []
        for _ in range(1000):
            first_name = fake.first_name()
            last_name = fake.last_name()
            mail =  fake.unique.email()
            phone_number = fake.unique.phone_number()
            address = fake.address()
            age = random.randint(18,90)
            customers_data.append((first_name, last_name, mail, phone_number, address, age))
        
        sql_customer = '''
        INSERT INTO customers (first_name, last_name, mail, phone_number, address, age) VALUES (%s, %s, %s, %s, %s, %s)
        '''
        cursor.executemany(sql_customer, customers_data)
        connection.commit()
        print(f'{cursor.rowcount} records inserted (customers).')


        cursor.execute("SELECT id_customer FROM customers")
        valid_ids = [row[0] for row in cursor.fetchall()]


        transaction_data = []
        payment_methods = ['Credit Card', 'PayPal', 'Debit Card', 'Apple Pay', 'Google Pay']
        for _ in range(5000):
            id_customer = random.choice(valid_ids)

            days_ago = random.randint(0, 365)
            transaction_date = (datetime.now() - timedelta(days=days_ago))

            payment_method = random.choice(payment_methods)
            total_amount = round(random.uniform(5.00, 500.00), 2)
            transaction_data.append((id_customer, transaction_date, payment_method, total_amount))
        
        sql_transaction = '''
        INSERT INTO transactions (id_customer, transaction_date, payment_method, total_amount) VALUES (%s, %s, %s, %s)
        '''
        cursor.executemany(sql_transaction, transaction_data)
        connection.commit()
        print(f'{cursor.rowcount} records inserted (transactions).')

    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection is closed")

if __name__ == '__main__':
    generate_data()
