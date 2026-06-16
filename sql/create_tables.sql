-- ============================================================
-- Airline Customer Experience & Satisfaction Analytics
-- Database: airline_db
-- CREATE TABLE Statements (PostgreSQL)
-- ============================================================

-- Table: dim_passenger
-- Stores passenger demographic information
CREATE TABLE dim_passenger (
    passenger_id  INTEGER PRIMARY KEY,
    gender        VARCHAR(10)  NOT NULL,
    customer_type VARCHAR(30)  NOT NULL,
    age           INTEGER      NOT NULL,
    age_group     VARCHAR(10)
);

-- Table: dim_flight
-- Stores flight details
CREATE TABLE dim_flight (
    flight_id         INTEGER PRIMARY KEY,
    type_of_travel    VARCHAR(20) NOT NULL,
    class             VARCHAR(15) NOT NULL,
    flight_distance   INTEGER,
    distance_category VARCHAR(10)
);

-- Table: fact_satisfaction
-- Stores passenger satisfaction survey responses
CREATE TABLE fact_satisfaction (
    id               INTEGER PRIMARY KEY,
    passenger_id     INTEGER REFERENCES dim_passenger(passenger_id),
    flight_id        INTEGER REFERENCES dim_flight(flight_id),
    wifi_service     SMALLINT CHECK (wifi_service BETWEEN 0 AND 5),
    time_convenient  SMALLINT CHECK (time_convenient BETWEEN 0 AND 5),
    online_booking   SMALLINT CHECK (online_booking BETWEEN 0 AND 5),
    gate_location    SMALLINT CHECK (gate_location BETWEEN 0 AND 5),
    food_drink       SMALLINT CHECK (food_drink BETWEEN 0 AND 5),
    online_boarding  SMALLINT CHECK (online_boarding BETWEEN 0 AND 5),
    seat_comfort     SMALLINT CHECK (seat_comfort BETWEEN 0 AND 5),
    entertainment    SMALLINT CHECK (entertainment BETWEEN 0 AND 5),
    onboard_service  SMALLINT CHECK (onboard_service BETWEEN 0 AND 5),
    legroom          SMALLINT CHECK (legroom BETWEEN 0 AND 5),
    baggage_handling SMALLINT CHECK (baggage_handling BETWEEN 0 AND 5),
    checkin_service  SMALLINT CHECK (checkin_service BETWEEN 0 AND 5),
    inflight_service SMALLINT CHECK (inflight_service BETWEEN 0 AND 5),
    cleanliness      SMALLINT CHECK (cleanliness BETWEEN 0 AND 5),
    departure_delay  REAL,
    arrival_delay    REAL,
    satisfaction     VARCHAR(30) NOT NULL
);
