import psycopg2 as db

database = db.connect(dbname="postgres", host="localhost", user="postgres", password="1111", port="5432")

def write_to_db(query, data):
    cursor = database.cursor()
    cursor.execute(query, data)
    database.commit()
    cursor.close()

