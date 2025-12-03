import requests as req
from tqdm import tqdm
import time
import psycopg2 as db

database = db.connect(dbname="postgres", host="localhost", user="postgres", password="1111", port="5432")

API_KEY = "9035ef2ce3385945ce2021c2ffd8c06d"

def save_to_db(query, data):
    cursor = database.cursor()
    cursor.execute(query, data)
    database.commit()
    cursor.close()

def get_city_coord(city_name:str) -> tuple:
    data = req.get(f"http://api.openweathermap.org/geo/1.0/direct?q={city_name}&appid={API_KEY}").json()[0]
    return data['lat'], data['lon']

def get_city_data(city_name:str) -> dict:
    lat, lon = get_city_coord(city_name)
    data = req.get(f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={API_KEY}").json()
    
    #Make data include the city name
    data['city'] = city_name

    return data

city_list_usa = [
    "New York", "Los Angeles", "Chicago", "Houston", "Phoenix",
    "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose"
]

city_list_india = [
    "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Ahmedabad",
    "Chennai", "Kolkata", "Surat", "Pune", "Jaipur"
]

if __name__ == "__main__":
    while True:
        usa_data = []
        for city in tqdm(city_list_usa):
            city_data = get_city_data(city)
            usa_data.append(city_data)

        india_data = []
        for city in tqdm(city_list_india):
            city_data = get_city_data(city)
            india_data.append(city_data)

        #Save the data into database
        for data in usa_data:
            city = data['city']
            components = data['list'][0]['components']
            timestamp = data['list'][0]['dt']

            query = """
            INSERT INTO air_quality_usa (city, timestamp, pm2_5, pm10, no2, o3, co, so2)
            VALUES (%s, to_timestamp(%s), %s, %s, %s, %s, %s, %s)
            """
            values = (
                city,
                timestamp,
                components.get('pm2_5'),
                components.get('pm10'),
                components.get('no2'),
                components.get('o3'),
                components.get('co'),
                components.get('so2')
            )
            save_to_db(query, values)

        for data in india_data:
            city = data['city']
            components = data['list'][0]['components']
            timestamp = data['list'][0]['dt']

            query = """
            INSERT INTO air_quality_india (city, timestamp, pm2_5, pm10, no2, o3, co, so2)
            VALUES (%s, to_timestamp(%s), %s, %s, %s, %s, %s, %s)
            """
            values = (
                city,
                timestamp,
                components.get('pm2_5'),
                components.get('pm10'),
                components.get('no2'),
                components.get('o3'),
                components.get('co'),
                components.get('so2')
            )
            save_to_db(query, values)
        print("Data saved to database. Timestamp:", time.ctime())
        time.sleep(600)