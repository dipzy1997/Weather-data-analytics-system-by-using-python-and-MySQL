from scraper import get_weather_data
from db_config import connect_db
import pandas as pd

def insert_data(city, temperature, condition, current_time):
    conn = connect_db()
    cursor = conn.cursor()
    
    query = """
    INSERT INTO weather_data(city, temperature, weather_condition, recorded_at) 
    VALUES(%s, %s, %s, %s)
    """
    
    values = (city, temperature, condition, current_time)
    
    cursor.execute(query, values)
    conn.commit()
    
    cursor.close()
    conn.close()
    
    
    
def fetch_data():
    conn = connect_db()
    
    query = "SELECT * FROM weather_data"
    df = pd.read_sql(query, conn)
    
    conn.close()
    return df


    
    