-- -- -- Drop tables in reverse order of dependency
-- -- DROP TABLE IF EXISTS stop_events;
-- -- DROP TABLE IF EXISTS trips;
-- -- DROP TABLE IF EXISTS line_stops;
-- -- DROP TABLE IF EXISTS stops;
-- -- DROP TABLE IF EXISTS lines;

-- -- CREATE TABLE lines (
-- --     line_name VARCHAR(50) PRIMARY KEY,
-- --     vehicle_type VARCHAR(10) CHECK (vehicle_type IN ('rail', 'bus'))
-- -- );

-- -- CREATE TABLE stops (
-- --     stop_name VARCHAR(100) PRIMARY KEY,
-- --     latitude DECIMAL(9,6) NOT NULL,
-- --     longitude DECIMAL(9,6) NOT NULL
-- -- );

-- -- CREATE TABLE line_stops (
-- --     line_name VARCHAR(50) REFERENCES lines(line_name),
-- --     stop_name VARCHAR(100) REFERENCES stops(stop_name),
-- --     sequence_number INTEGER NOT NULL,
-- --     time_offset_minutes INTEGER NOT NULL,
-- --     PRIMARY KEY (line_name, stop_name),
-- --     UNIQUE (line_name, sequence_number)
-- -- );

-- -- CREATE TABLE trips (
-- --     trip_id VARCHAR(20) PRIMARY KEY,
-- --     line_name VARCHAR(50) REFERENCES lines(line_name),
-- --     scheduled_departure TIMESTAMP NOT NULL,
-- --     vehicle_id VARCHAR(20) NOT NULL
-- -- );

-- -- CREATE TABLE stop_events (
-- --     event_id SERIAL PRIMARY KEY,
-- --     trip_id VARCHAR(20) REFERENCES trips(trip_id),
-- --     stop_name VARCHAR(100) REFERENCES stops(stop_name),
-- --     scheduled TIMESTAMP NOT NULL,
-- --     actual TIMESTAMP NOT NULL,
-- --     passengers_on INTEGER CHECK (passengers_on >= 0),
-- --     passengers_off INTEGER CHECK (passengers_off >= 0)
-- -- );


-- -- Drop tables in reverse order of dependency
-- DROP TABLE IF EXISTS stop_events;
-- DROP TABLE IF EXISTS trips;
-- DROP TABLE IF EXISTS line_stops;
-- DROP TABLE IF EXISTS stops;
-- DROP TABLE IF EXISTS lines;

-- CREATE TABLE lines (
--     line_name VARCHAR(50) PRIMARY KEY,
--     vehicle_type VARCHAR(10) CHECK (vehicle_type IN ('rail', 'bus'))
-- );

-- CREATE TABLE stops (
--     stop_name VARCHAR(100) PRIMARY KEY,
--     latitude DECIMAL(9,6) NOT NULL,
--     longitude DECIMAL(9,6) NOT NULL
-- );

-- CREATE TABLE line_stops (
--     line_name VARCHAR(50) REFERENCES lines(line_name),
--     stop_name VARCHAR(100) REFERENCES stops(stop_name),
--     sequence INTEGER NOT NULL,
--     time_offset INTEGER NOT NULL,
--     PRIMARY KEY (line_name, sequence)
-- );

-- CREATE TABLE trips (
--     trip_id VARCHAR(20) PRIMARY KEY,
--     line_name VARCHAR(50) REFERENCES lines(line_name),
--     scheduled_departure TIMESTAMP NOT NULL,
--     vehicle_id VARCHAR(20) NOT NULL
-- );

-- CREATE TABLE stop_events (
--     event_id SERIAL PRIMARY KEY,
--     trip_id VARCHAR(20) REFERENCES trips(trip_id),
--     stop_name VARCHAR(100) REFERENCES stops(stop_name),
--     scheduled TIMESTAMP NOT NULL,
--     actual TIMESTAMP NOT NULL,
--     passengers_on INTEGER CHECK (passengers_on >= 0),
--     passengers_off INTEGER CHECK (passengers_off >= 0)
-- );



DROP TABLE IF EXISTS stop_events;
DROP TABLE IF EXISTS trips;
DROP TABLE IF EXISTS line_stops;
DROP TABLE IF EXISTS stops;
DROP TABLE IF EXISTS lines;

CREATE TABLE lines (
    line_name VARCHAR(50) PRIMARY KEY,
    vehicle_type VARCHAR(10) CHECK (vehicle_type IN ('rail', 'bus'))
);

CREATE TABLE stops (
    stop_name VARCHAR(100) PRIMARY KEY,
    latitude DECIMAL(9,6) NOT NULL,
    longitude DECIMAL(9,6) NOT NULL
);

CREATE TABLE line_stops (
    line_name VARCHAR(50) REFERENCES lines(line_name),
    stop_name VARCHAR(100) REFERENCES stops(stop_name),
    sequence INTEGER NOT NULL,
    time_offset INTEGER NOT NULL,
    PRIMARY KEY (line_name, sequence)
);

CREATE TABLE trips (
    trip_id VARCHAR(20) PRIMARY KEY,
    line_name VARCHAR(50) REFERENCES lines(line_name),
    scheduled_departure TIMESTAMP NOT NULL,
    vehicle_id VARCHAR(20) NOT NULL
);

CREATE TABLE stop_events (
    event_id SERIAL PRIMARY KEY,
    trip_id VARCHAR(20) REFERENCES trips(trip_id),
    stop_name VARCHAR(100) REFERENCES stops(stop_name),
    scheduled TIMESTAMP NOT NULL,
    actual TIMESTAMP NOT NULL,
    passengers_on INTEGER CHECK (passengers_on >= 0),
    passengers_off INTEGER CHECK (passengers_off >= 0)
);