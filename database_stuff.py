import psycopg2 as db

database = db.connect(dbname="postgres", host="localhost", user="postgres", password="1111", port="5432")

def write_to_db(query, data):
    cursor = database.cursor()
    cursor.execute(query, data)
    database.commit()
    cursor.close()

def query(query, data=None, to_print=False):
    cursor = database.cursor()
    if data:
        cursor.execute(query, data)
    else:
        cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()
    if to_print:
        for row in results:
            print(row)
    return results

def init_database():
    cursor = database.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS air_quality_usa (
        id SERIAL PRIMARY KEY,
        city VARCHAR(100),
        timestamp TIMESTAMP,
        pm2_5 FLOAT,
        pm10 FLOAT,
        no2 FLOAT,
        o3 FLOAT,
        co FLOAT,
        so2 FLOAT
    );
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS air_quality_india (
        id SERIAL PRIMARY KEY,
        city VARCHAR(100),
        timestamp TIMESTAMP,
        pm2_5 FLOAT,
        pm10 FLOAT,
        no2 FLOAT,
        o3 FLOAT,
        co FLOAT,
        so2 FLOAT
    );
    """)
    database.commit()
    cursor.close()

if __name__ == "__main__":
    from test import analyze_air_quality
    init_database()
    query("SELECT DISTINCT city FROM air_quality_usa;", to_print=True)
    data = query("SELECT city, pm2_5, pm10, no2, o3, co, so2, timestamp FROM air_quality_usa ORDER BY city, timestamp;", to_print=False)
    city_temp = ""
    for row in data:
        status = analyze_air_quality({"pm2_5": row[1], "pm10": row[2], "no2": row[3], "o3": row[4], "co": row[5], "so2": row[6]}) 
        if status['status'] != "Good":
            if row[0] != city_temp:
                print("\n")
            print(f"City: {row[0]}, Air Quality Status: {status['status']}, Timestamp {row[7]}")
            city_temp = row[0]
