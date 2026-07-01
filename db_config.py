import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Dipanwita@1997mysql",
        database="weather_data_analytics_db"
    )