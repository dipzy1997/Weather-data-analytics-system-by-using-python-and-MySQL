from scraper import get_weather_data
from db_config import connect_db
from fetchdata import insert_data, fetch_data
import pandas as pd


def run():
    city = input("Enter city name: ")
    
    temperature, condition, current_time = get_weather_data(city)
    
    print(f"Temperature: {temperature}")
    print(f"Weather Condition: {condition}")
    print(f"Current Time: {current_time}")
    
    insert_data(city, temperature, condition, current_time)
    
    print("Saved to database successfully!")
    
    df = fetch_data()
    
    return df


if __name__ == "__main__":
    run()
    

    