# ✈️ Airline Customer Experience & Satisfaction Analytics

A comprehensive SQL-based analytics project that explores airline passenger satisfaction data using **PostgreSQL**. The project includes database schema design, data loading, and 20 analytical queries covering demographics, flight details, and satisfaction survey responses.

## 📊 Project Overview

This project analyzes airline customer satisfaction data across three dimensions:

- **Passenger Demographics** — gender, age, customer type, and age groups
- **Flight Details** — travel type, class, distance, and distance categories
- **Satisfaction Surveys** — 14 service ratings (Wi-Fi, comfort, boarding, etc.), delays, and overall satisfaction

### Database Schema

```
┌──────────────────┐     ┌────────────────────┐     ┌──────────────────┐
│  dim_passenger   │     │ fact_satisfaction   │     │   dim_flight     │
├──────────────────┤     ├────────────────────┤     ├──────────────────┤
│ passenger_id PK  │◄────│ passenger_id FK    │     │ flight_id PK     │
│ gender           │     │ flight_id FK       │────►│ type_of_travel   │
│ customer_type    │     │ wifi_service       │     │ class            │
│ age              │     │ time_convenient    │     │ flight_distance  │
│ age_group        │     │ online_booking     │     │ distance_category│
└──────────────────┘     │ gate_location      │     └──────────────────┘
                         │ food_drink         │
                         │ online_boarding    │
                         │ seat_comfort       │
                         │ entertainment      │
                         │ onboard_service    │
                         │ legroom            │
                         │ baggage_handling   │
                         │ checkin_service    │
                         │ inflight_service   │
                         │ cleanliness        │
                         │ departure_delay    │
                         │ arrival_delay      │
                         │ satisfaction       │
                         └────────────────────┘
```

## 🛠️ Tech Stack

- **Database**: PostgreSQL
- **Language**: Python 3 (with `psycopg2`)
- **Data Format**: CSV

## 📁 Project Structure

```
├── setup_and_analyze.py        # Automated setup: creates DB, tables, loads data, runs queries
├── sql/
│   ├── create_tables.sql       # DDL — table definitions
│   └── queries.sql             # 20 analytical SQL queries
├── project_data/
│   ├── dim_passenger.csv       # Passenger demographics
│   ├── dim_flight.csv          # Flight information
│   └── fact_satisfaction.csv   # Satisfaction survey responses
└── Student_1_Airline_Project_Guide.pdf  # Project guide document
```

## 🚀 Getting Started

### Prerequisites

- **PostgreSQL** installed and running on `localhost:5432`
- **Python 3** with the `psycopg2` library

```bash
pip install psycopg2-binary
```

### Setup & Run

1. Clone the repository:
   ```bash
   git clone https://github.com/salmanulfariz7359-max/Airline-Satisfaction-Analytics.git
   cd Airline-Satisfaction-Analytics
   ```

2. Update the connection details in `setup_and_analyze.py` if needed:
   ```python
   HOST = 'localhost'
   PORT = 5432
   USER = 'postgres'
   PASSWORD = 'your_password'
   ```

3. Run the automated setup script:
   ```bash
   python setup_and_analyze.py
   ```

   This will:
   - Create the `airline_db` database
   - Create all three tables with constraints
   - Load CSV data into the tables
   - Execute and display results for all 20 analytical queries

## 📝 Analytical Queries

The project includes 20 SQL queries demonstrating various techniques:

| #   | Query Description                                      | Techniques Used                |
| --- | ------------------------------------------------------ | ------------------------------ |
| Q1  | First 10 passenger records                             | `LIMIT`                        |
| Q2  | Female loyal customers                                 | `WHERE`, `AND`                 |
| Q3  | Total flight count                                     | `COUNT`                        |
| Q4  | Average passenger age                                  | `AVG`, `ROUND`                 |
| Q5  | Unique flight classes                                  | `DISTINCT`                     |
| Q6  | Max & min flight distances                             | `MAX`, `MIN`                   |
| Q7  | Satisfaction level counts                              | `GROUP BY`                     |
| Q8  | Age group distribution                                 | `GROUP BY`, `ORDER BY`         |
| Q9  | Average departure delay by travel type                 | `JOIN`, `AVG`, `ROUND`         |
| Q10 | Classes with 5,000+ passengers                         | `HAVING`                       |
| Q11 | Uppercase/lowercase transformations                    | `UPPER`, `LOWER`               |
| Q12 | Combined passenger profiles                            | `CONCAT`                       |
| Q13 | Shortened distance categories                          | `LEFT`                         |
| Q14 | Character position in strings                          | `POSITION`                     |
| Q15 | Text replacement in customer type                      | `REPLACE`                      |
| Q16 | 60+ age group demographics                             | `LIKE`                         |
| Q17 | Flights of passengers older than 80                    | Subquery                       |
| Q18 | Gender, class, and distance for all passengers         | `INNER JOIN`                   |
| Q19 | Eco class passengers with 5-star Wi-Fi                 | Multi-table `JOIN`, `WHERE`    |
| Q20 | Flights exceeding average distance                     | `CTE` (Common Table Expression)|

## 📄 License

This project is for educational purposes as part of the SkillSpark SQL curriculum.
