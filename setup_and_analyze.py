import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import csv
import os
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Connection details
HOST = 'localhost'
PORT = 5432
USER = 'postgres'
PASSWORD = '12345678'
DB_NAME = 'airline_db'

DATA_DIR = r'c:\Users\salma\OneDrive\Documents\SKILLSPARK\SQL\New folder\project_data'

# ============ STEP 1: Create Database ============
print("=" * 60)
print("STEP 1: Creating database...")
print("=" * 60)

conn = psycopg2.connect(host=HOST, port=PORT, user=USER, password=PASSWORD, dbname='postgres')
conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
cur = conn.cursor()

# Drop and recreate
cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (DB_NAME,))
if cur.fetchone():
    # Terminate existing connections
    cur.execute(f"""
        SELECT pg_terminate_backend(pg_stat_activity.pid)
        FROM pg_stat_activity
        WHERE pg_stat_activity.datname = '{DB_NAME}' AND pid <> pg_backend_pid();
    """)
    cur.execute(f"DROP DATABASE {DB_NAME}")
    print(f"  Dropped existing database '{DB_NAME}'")

cur.execute(f"CREATE DATABASE {DB_NAME}")
print(f"  Created database '{DB_NAME}'")
cur.close()
conn.close()

# ============ STEP 2: Create Tables ============
print("\n" + "=" * 60)
print("STEP 2: Creating tables...")
print("=" * 60)

conn = psycopg2.connect(host=HOST, port=PORT, user=USER, password=PASSWORD, dbname=DB_NAME)
conn.autocommit = True
cur = conn.cursor()

# Create tables (using INTEGER for passenger_id and flight_id since CSVs provide them)
cur.execute("""
CREATE TABLE dim_passenger (
    passenger_id  INTEGER PRIMARY KEY,
    gender        VARCHAR(10)  NOT NULL,
    customer_type VARCHAR(30)  NOT NULL,
    age           INTEGER      NOT NULL,
    age_group     VARCHAR(10)
);
""")
print("  Created dim_passenger")

cur.execute("""
CREATE TABLE dim_flight (
    flight_id        INTEGER PRIMARY KEY,
    type_of_travel   VARCHAR(20) NOT NULL,
    class            VARCHAR(15) NOT NULL,
    flight_distance  INTEGER,
    distance_category VARCHAR(10)
);
""")
print("  Created dim_flight")

cur.execute("""
CREATE TABLE fact_satisfaction (
    id              INTEGER PRIMARY KEY,
    passenger_id    INTEGER REFERENCES dim_passenger(passenger_id),
    flight_id       INTEGER REFERENCES dim_flight(flight_id),
    wifi_service    SMALLINT CHECK (wifi_service BETWEEN 0 AND 5),
    time_convenient SMALLINT CHECK (time_convenient BETWEEN 0 AND 5),
    online_booking  SMALLINT CHECK (online_booking BETWEEN 0 AND 5),
    gate_location   SMALLINT CHECK (gate_location BETWEEN 0 AND 5),
    food_drink      SMALLINT CHECK (food_drink BETWEEN 0 AND 5),
    online_boarding SMALLINT CHECK (online_boarding BETWEEN 0 AND 5),
    seat_comfort    SMALLINT CHECK (seat_comfort BETWEEN 0 AND 5),
    entertainment   SMALLINT CHECK (entertainment BETWEEN 0 AND 5),
    onboard_service SMALLINT CHECK (onboard_service BETWEEN 0 AND 5),
    legroom         SMALLINT CHECK (legroom BETWEEN 0 AND 5),
    baggage_handling SMALLINT CHECK (baggage_handling BETWEEN 0 AND 5),
    checkin_service  SMALLINT CHECK (checkin_service BETWEEN 0 AND 5),
    inflight_service SMALLINT CHECK (inflight_service BETWEEN 0 AND 5),
    cleanliness      SMALLINT CHECK (cleanliness BETWEEN 0 AND 5),
    departure_delay  REAL,
    arrival_delay    REAL,
    satisfaction     VARCHAR(30) NOT NULL
);
""")
print("  Created fact_satisfaction")

# ============ STEP 3: Load CSV Data ============
print("\n" + "=" * 60)
print("STEP 3: Loading CSV data...")
print("=" * 60)

# Load dim_passenger
with open(os.path.join(DATA_DIR, 'dim_passenger.csv'), 'r', encoding='utf-8') as f:
    next(f)  # skip header
    cur.copy_expert("COPY dim_passenger FROM STDIN WITH (FORMAT csv)", f)
cur.execute("SELECT COUNT(*) FROM dim_passenger")
count = cur.fetchone()[0]
print(f"  dim_passenger: {count} rows loaded")

# Load dim_flight
with open(os.path.join(DATA_DIR, 'dim_flight.csv'), 'r', encoding='utf-8') as f:
    next(f)  # skip header
    cur.copy_expert("COPY dim_flight FROM STDIN WITH (FORMAT csv)", f)
cur.execute("SELECT COUNT(*) FROM dim_flight")
count = cur.fetchone()[0]
print(f"  dim_flight: {count} rows loaded")

# Load fact_satisfaction
with open(os.path.join(DATA_DIR, 'fact_satisfaction.csv'), 'r', encoding='utf-8') as f:
    next(f)  # skip header
    cur.copy_expert("COPY fact_satisfaction FROM STDIN WITH (FORMAT csv)", f)
cur.execute("SELECT COUNT(*) FROM fact_satisfaction")
count = cur.fetchone()[0]
print(f"  fact_satisfaction: {count} rows loaded")

# Sanity check
print("\n  Sanity Check (join verification):")
cur.execute("""
    SELECT f.id, p.gender, fl.class, f.satisfaction
    FROM fact_satisfaction f
    JOIN dim_passenger p ON p.passenger_id = f.passenger_id
    JOIN dim_flight fl ON fl.flight_id = f.flight_id
    LIMIT 5;
""")
rows = cur.fetchall()
print(f"  {'id':<10} {'gender':<10} {'class':<15} {'satisfaction'}")
print(f"  {'-'*10} {'-'*10} {'-'*15} {'-'*25}")
for r in rows:
    print(f"  {r[0]:<10} {r[1]:<10} {r[2]:<15} {r[3]}")

# ============ STEP 4: Run 20 Analytical Queries ============
print("\n" + "=" * 60)
print("STEP 4: Running 20 Analytical Queries...")
print("=" * 60)

queries = {
    "Q1: First 10 records of passenger demographics": """
        SELECT * FROM dim_passenger
        LIMIT 10;
    """,

    "Q2: Details of female loyal customers": """
        SELECT * FROM dim_passenger
        WHERE gender = 'Female' AND customer_type = 'Loyal Customer';
    """,

    "Q3: Total number of flights recorded": """
        SELECT COUNT(*) AS total_flights FROM dim_flight;
    """,

    "Q4: Average age of all passengers": """
        SELECT ROUND(AVG(age), 2) AS average_age FROM dim_passenger;
    """,

    "Q5: List of unique flight classes available": """
        SELECT DISTINCT class FROM dim_flight;
    """,

    "Q6: Maximum and minimum flight distances recorded": """
        SELECT MAX(flight_distance) AS max_distance, MIN(flight_distance) AS min_distance
        FROM dim_flight;
    """,

    "Q7: Total passenger count by satisfaction level": """
        SELECT satisfaction, COUNT(*) AS passenger_count
        FROM fact_satisfaction
        GROUP BY satisfaction;
    """,

    "Q8: Passenger count in each age group (ordered alphabetically)": """
        SELECT age_group, COUNT(*) AS passenger_count
        FROM dim_passenger
        GROUP BY age_group
        ORDER BY age_group ASC;
    """,

    "Q9: Average departure delay by type of travel": """
        SELECT fl.type_of_travel, ROUND(AVG(f.departure_delay)::numeric, 2) AS avg_departure_delay
        FROM fact_satisfaction f
        JOIN dim_flight fl ON fl.flight_id = f.flight_id
        GROUP BY fl.type_of_travel;
    """,

    "Q10: Flight classes with more than 5,000 passengers": """
        SELECT fl.class, COUNT(*) AS passenger_count
        FROM fact_satisfaction f
        JOIN dim_flight fl ON fl.flight_id = f.flight_id
        GROUP BY fl.class
        HAVING COUNT(*) > 5000;
    """,

    "Q11: Customer types in uppercase and genders in lowercase": """
        SELECT UPPER(customer_type) AS customer_type_upper, LOWER(gender) AS gender_lower
        FROM dim_passenger;
    """,

    "Q12: Passenger profile showing gender and age group combined": """
        SELECT CONCAT(gender, ' - ', age_group) AS passenger_profile
        FROM dim_passenger;
    """,

    "Q13: First 3 characters of the distance categories": """
        SELECT DISTINCT LEFT(distance_category, 3) AS short_category
        FROM dim_flight;
    """,

    "Q14: Position of the '-' character in the age group strings": """
        SELECT age_group, POSITION('-' IN age_group) AS dash_position
        FROM dim_passenger;
    """,

    "Q15: Passenger records with 'Customer' replaced by 'Client'": """
        SELECT passenger_id, gender, REPLACE(customer_type, 'Customer', 'Client') AS customer_type, age, age_group
        FROM dim_passenger;
    """,

    "Q16: Demographics of passengers in the '60+' age group (using LIKE)": """
        SELECT * FROM dim_passenger
        WHERE age_group LIKE '%+%';
    """,

    "Q17: Details of flights taken by passengers older than 80 (subquery)": """
        SELECT * FROM dim_flight
        WHERE flight_id IN (
            SELECT f.flight_id FROM fact_satisfaction f
            JOIN dim_passenger p ON p.passenger_id = f.passenger_id
            WHERE p.age > 80
        );
    """,

    "Q18: Passenger gender, flight class, and flight distance (INNER JOIN)": """
        SELECT p.gender, fl.class, fl.flight_distance
        FROM fact_satisfaction f
        INNER JOIN dim_passenger p ON p.passenger_id = f.passenger_id
        INNER JOIN dim_flight fl ON fl.flight_id = f.flight_id;
    """,

    "Q19: Passenger satisfaction and Wi-Fi ratings of 5 on Eco class flights": """
        SELECT p.passenger_id, p.gender, fl.class, f.wifi_service, f.satisfaction
        FROM fact_satisfaction f
        JOIN dim_passenger p ON p.passenger_id = f.passenger_id
        JOIN dim_flight fl ON fl.flight_id = f.flight_id
        WHERE f.wifi_service = 5 AND fl.class = 'Eco';
    """,

    "Q20: Flights with distances greater than the average (using CTE)": """
        WITH avg_distance AS (
            SELECT AVG(flight_distance) AS avg_dist FROM dim_flight
        )
        SELECT fl.*
        FROM dim_flight fl, avg_distance ad
        WHERE fl.flight_distance > ad.avg_dist;
    """
}

# Also collect results for the SQL file
query_results = {}

for title, query in queries.items():
    print(f"\n{'─' * 60}")
    print(f"  {title}")
    print(f"{'─' * 60}")
    cur.execute(query)
    colnames = [desc[0] for desc in cur.description]
    rows = cur.fetchall()
    query_results[title] = (colnames, rows)

    # Limit display for large result sets
    display_rows = rows[:15]
    total = len(rows)

    # Print column headers
    header = " | ".join(f"{c:<20}" for c in colnames)
    print(f"  {header}")
    print(f"  {'─' * len(header)}")

    for r in display_rows:
        row_str = " | ".join(f"{str(v):<20}" for v in r)
        print(f"  {row_str}")

    if total > 15:
        print(f"  ... ({total} total rows, showing first 15)")
    else:
        print(f"  ({total} rows)")

cur.close()
conn.close()

print("\n" + "=" * 60)
print("ALL DONE! Database created and all 20 queries executed successfully.")
print("=" * 60)
