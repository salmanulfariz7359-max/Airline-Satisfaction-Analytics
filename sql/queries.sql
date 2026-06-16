-- ============================================================
-- Airline Customer Experience & Satisfaction Analytics
-- 20 SQL Analytical Queries
-- ============================================================

-- Q1: First 10 records of passenger demographics.
SELECT * FROM dim_passenger
LIMIT 10;


-- Q2: Details of female loyal customers.
SELECT * FROM dim_passenger
WHERE gender = 'Female' AND customer_type = 'Loyal Customer';


-- Q3: Total number of flights recorded.
SELECT COUNT(*) AS total_flights FROM dim_flight;


-- Q4: Average age of all passengers.
SELECT ROUND(AVG(age), 2) AS average_age FROM dim_passenger;


-- Q5: List of unique flight classes available.
SELECT DISTINCT class FROM dim_flight;


-- Q6: Maximum and minimum flight distances recorded.
SELECT MAX(flight_distance) AS max_distance, MIN(flight_distance) AS min_distance
FROM dim_flight;


-- Q7: Total passenger count by satisfaction level.
SELECT satisfaction, COUNT(*) AS passenger_count
FROM fact_satisfaction
GROUP BY satisfaction;


-- Q8: Passenger count in each age group (ordered alphabetically).
SELECT age_group, COUNT(*) AS passenger_count
FROM dim_passenger
GROUP BY age_group
ORDER BY age_group ASC;


-- Q9: Average departure delay by type of travel.
SELECT fl.type_of_travel, ROUND(AVG(f.departure_delay)::numeric, 2) AS avg_departure_delay
FROM fact_satisfaction f
JOIN dim_flight fl ON fl.flight_id = f.flight_id
GROUP BY fl.type_of_travel;


-- Q10: Flight classes with more than 5,000 passengers.
SELECT fl.class, COUNT(*) AS passenger_count
FROM fact_satisfaction f
JOIN dim_flight fl ON fl.flight_id = f.flight_id
GROUP BY fl.class
HAVING COUNT(*) > 5000;


-- Q11: Customer types in uppercase and genders in lowercase.
SELECT UPPER(customer_type) AS customer_type_upper, LOWER(gender) AS gender_lower
FROM dim_passenger;


-- Q12: Passenger profile showing gender and age group combined (e.g., 'Male - 25-40').
SELECT CONCAT(gender, ' - ', age_group) AS passenger_profile
FROM dim_passenger;


-- Q13: First 3 characters of the distance categories.
SELECT DISTINCT LEFT(distance_category, 3) AS short_category
FROM dim_flight;


-- Q14: Position of the '-' character in the age group strings.
SELECT age_group, POSITION('-' IN age_group) AS dash_position
FROM dim_passenger;


-- Q15: Passenger records with 'Customer' replaced by 'Client' in the customer type.
SELECT passenger_id, gender, REPLACE(customer_type, 'Customer', 'Client') AS customer_type, age, age_group
FROM dim_passenger;


-- Q16: Demographics of passengers in the '60+' age group (using LIKE for '+').
SELECT * FROM dim_passenger
WHERE age_group LIKE '%+%';


-- Q17: Details of flights taken by passengers older than 80 (using a subquery).
SELECT * FROM dim_flight
WHERE flight_id IN (
    SELECT f.flight_id FROM fact_satisfaction f
    JOIN dim_passenger p ON p.passenger_id = f.passenger_id
    WHERE p.age > 80
);


-- Q18: Passenger gender, flight class, and flight distance for all passengers (using INNER JOIN).
SELECT p.gender, fl.class, fl.flight_distance
FROM fact_satisfaction f
INNER JOIN dim_passenger p ON p.passenger_id = f.passenger_id
INNER JOIN dim_flight fl ON fl.flight_id = f.flight_id;


-- Q19: Passenger satisfaction and Wi-Fi ratings of 5 on Eco class flights.
SELECT p.passenger_id, p.gender, fl.class, f.wifi_service, f.satisfaction
FROM fact_satisfaction f
JOIN dim_passenger p ON p.passenger_id = f.passenger_id
JOIN dim_flight fl ON fl.flight_id = f.flight_id
WHERE f.wifi_service = 5 AND fl.class = 'Eco';


-- Q20: Details of flights with distances greater than the average flight distance (using a CTE).
WITH avg_distance AS (
    SELECT AVG(flight_distance) AS avg_dist FROM dim_flight
)
SELECT fl.*
FROM dim_flight fl, avg_distance ad
WHERE fl.flight_distance > ad.avg_dist;
