from api_request import mock_fetch_data
import psycopg2

def connect_to_db():
    print("connecting to postgreSQL database....")
    try:
        conn = psycopg2.connect(host="db",
        port= 5432,
        dbname="db",
        user="omaima",
        password="omaima"
        )
        return conn
    except psycopg2.Error as e:
        print(f"Database connection failed {e}")
        raise

def create_table(conn):
    print("creating table if not exist...")
    try:
        cursor=conn.cursor()
        cursor.execute("""
            CREATE SCHEMA IF NOT EXISTS dev;
            CREATE TABLE IF NOT EXISTS dev.raw_weather_data(
            id SERIAL PRIMARY KEY,
            city TEXT,
            temperature FLOAT,
            Weather_description TEXT,
            wind_speed FLOAT,
            time TIMESTAMP,
            inserted_at TIMESTAMP DEFAULT NOW(),
            utc_offset TEXT
            );
        """)
        conn.commit()
        print("Table was Created!")
    except psycopg2.Error as e:
        print(f"Error {e}")
        raise


def insert_records(conn, data):
    print("Inserting Weather data into the Database...")
    try:
        weather = data['current']
        location = data['location']
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO dev.raw_weather_data(
                city,
                temperature,
                weather_description,
                wind_speed,
                time,
                inserted_at,
                utc_offset
            ) VALUES (%s, %s, %s, %s, %s, NOW(), %s)
        """,
        (
            location['name'],
            weather['temperature'],
            weather['weather_descriptions'][0],
            weather['wind_speed'],
            location['localtime'],
            location['utc_offset']
        ))
        conn.commit()
        print("Data inserted successfully")

    except psycopg2.Error as e:
        print(f"Error {e}")
        raise

def main():
    try:
        data= mock_fetch_data()
        conn = connect_to_db()
        create_table(conn)
        insert_records(conn,data)
    except Exception as e:
        print(f"Error Occurred during execution {e}")
    finally:
        if 'conn' in locals():
            conn.close()
            print("Database Conection Closed.")

main()