# # import psycopg2
# # import csv
# # import os
# # import argparse

# # def load_data(datadir):
# #     conn = psycopg2.connect(
# #         host=os.getenv("DB_HOST", "db"),
# #         database="transit",
# #         user="transit",
# #         password="transit123"
# #     )
# #     cur = conn.cursor()

# #     print("Creating schema...")
# #     with open('schema.sql', 'r') as f:
# #         cur.execute(f.read())
    
# #     files = [
# #         ('lines.csv', "INSERT INTO lines VALUES (%s, %s)"),
# #         ('stops.csv', "INSERT INTO stops VALUES (%s, %s, %s)"),
# #         ('line_stops.csv', "INSERT INTO line_stops VALUES (%s, %s, %s, %s)"),
# #         ('trips.csv', "INSERT INTO trips VALUES (%s, %s, %s, %s)"),
# #         ('stop_events.csv', "INSERT INTO stop_events (trip_id, stop_name, scheduled, actual, passengers_on, passengers_off) VALUES (%s, %s, %s, %s, %s, %s)")
# #     ]

# #     total_rows = 0
# #     for filename, query in files:
# #         path = os.path.join(datadir, filename)
# #         with open(path, 'r') as f:
# #             reader = csv.reader(f)
# #             next(reader) # skip header
# #             rows = [tuple(row) for row in reader]
# #             cur.executemany(query, rows)
# #             print(f"Loading {filename}... {len(rows)} rows")
# #             total_rows += len(rows)

# #     conn.commit()
# #     print(f"\nTotal: {total_rows} rows loaded")
# #     cur.close()
# #     conn.close()

# # if __name__ == "__main__":
# #     parser = argparse.ArgumentParser()
# #     parser.add_argument('--datadir', required=True)
# #     args = parser.parse_args()
# #     load_data(args.datadir)


# import psycopg2
# import csv
# import os
# import argparse

# def load_data(datadir):
#     # Connect using provided defaults
#     conn = psycopg2.connect(
#         host=os.getenv("DB_HOST", "db"),
#         database="transit",
#         user="transit",
#         password="transit123"
#     )
#     cur = conn.cursor()

#     print("Creating schema...")
#     with open('schema.sql', 'r') as f:
#         cur.execute(f.read())
    
#     # Configuration for CSV loading
#     # We use "ON CONFLICT" for stops to handle the duplicate names in the dataset
#     files = [
#         ('lines.csv', "INSERT INTO lines (line_name, vehicle_type) VALUES (%s, %s)"),
#         ('stops.csv', "INSERT INTO stops (stop_name, latitude, longitude) VALUES (%s, %s, %s) ON CONFLICT (stop_name) DO NOTHING"),
#         ('line_stops.csv', "INSERT INTO line_stops (line_name, stop_name, sequence, time_offset) VALUES (%s, %s, %s, %s)"),
#         ('trips.csv', "INSERT INTO trips (trip_id, line_name, scheduled_departure, vehicle_id) VALUES (%s, %s, %s, %s)"),
#         ('stop_events.csv', "INSERT INTO stop_events (trip_id, stop_name, scheduled, actual, passengers_on, passengers_off) VALUES (%s, %s, %s, %s, %s, %s)")
#     ]

#     total_rows = 0
#     for filename, query in files:
#         path = os.path.join(datadir, filename)
#         if not os.path.exists(path):
#             print(f"Warning: {filename} not found in {datadir}")
#             continue
            
#         with open(path, 'r', encoding='utf-8-sig') as f:
#             reader = csv.reader(f)
#             next(reader) # skip header row
#             rows = [tuple(row) for row in reader]
#             cur.executemany(query, rows)
#             print(f"Loading {filename}... {len(rows)} rows")
#             total_rows += len(rows)

#     conn.commit()
#     print(f"\nTotal rows processed: {total_rows}")
#     cur.close()
#     conn.close()

# if __name__ == "__main__":
#     parser = argparse.ArgumentParser()
#     parser.add_argument('--datadir', required=True)
#     args = parser.parse_args()
#     load_data(args.datadir)



import psycopg2
import csv
import os
import argparse

def load_data(datadir):
    conn = psycopg2.connect(host="db", database="transit", user="transit", password="transit123")
    cur = conn.cursor()

    print("Creating schema...")
    with open('schema.sql', 'r') as f:
        cur.execute(f.read())
    
    # Order matters for Foreign Keys
    files = [
        ('lines.csv', "INSERT INTO lines VALUES (%s, %s)"),
        ('stops.csv', "INSERT INTO stops VALUES (%s, %s, %s) ON CONFLICT (stop_name) DO NOTHING"),
        ('line_stops.csv', "INSERT INTO line_stops VALUES (%s, %s, %s, %s)"),
        ('trips.csv', "INSERT INTO trips VALUES (%s, %s, %s, %s)"),
        ('stop_events.csv', "INSERT INTO stop_events (trip_id, stop_name, scheduled, actual, passengers_on, passengers_off) VALUES (%s, %s, %s, %s, %s, %s)")
    ]

    total = 0
    for filename, query in files:
        path = os.path.join(datadir, filename)
        with open(path, 'r', encoding='utf-8-sig') as f:
            reader = csv.reader(f)
            next(reader)
            # Clean data: strip whitespace from names
            rows = []
            for row in reader:
                cleaned = [item.strip() if isinstance(item, str) else item for item in row]
                rows.append(tuple(cleaned))
            
            cur.executemany(query, rows)
            print(f"Loading {filename}... {len(rows)} rows")
            total += len(rows)

    conn.commit()
    print(f"\nTotal: {total} rows loaded")
    cur.close()
    conn.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--datadir', required=True)
    load_data(parser.parse_args().datadir)