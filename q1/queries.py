# import psycopg2
# import json
# import argparse
# import sys
# from psycopg2.extras import RealDictCursor

# QUERIES = {
#     "Q1": ("Route 20 stops in order", 
#            "SELECT stop_name, sequence_number as sequence, time_offset_minutes as time_offset FROM line_stops WHERE line_name = 'Route 20' ORDER BY sequence_number"),
#     "Q2": ("Trips during morning rush", 
#            "SELECT trip_id, line_name, scheduled_departure FROM trips WHERE EXTRACT(HOUR FROM scheduled_departure) BETWEEN 7 AND 8"),
#     "Q3": ("Transfer stops", 
#            "SELECT stop_name, COUNT(line_name) as line_count FROM line_stops GROUP BY stop_name HAVING COUNT(line_name) >= 2"),
#     "Q4": ("Complete route for trip T0001", 
#            "SELECT se.stop_name, se.scheduled, se.actual FROM stop_events se WHERE se.trip_id = 'T0001' ORDER BY se.scheduled"),
#     "Q5": ("Routes serving Wilshire/Veteran & Le Conte/Broxton", 
#            "SELECT line_name FROM line_stops WHERE stop_name = 'Wilshire / Veteran' INTERSECT SELECT line_name FROM line_stops WHERE stop_name = 'Le Conte / Broxton'"),
#     "Q6": ("Average ridership by line", 
#            "SELECT t.line_name, AVG(se.passengers_on) as avg_passengers FROM trips t JOIN stop_events se ON t.trip_id = se.trip_id GROUP BY t.line_name"),
#     "Q7": ("Top 10 busiest stops", 
#            "SELECT stop_name, SUM(passengers_on + passengers_off) as total_activity FROM stop_events GROUP BY stop_name ORDER BY total_activity DESC LIMIT 10"),
#     "Q8": ("Count delays by line (>2 min late)", 
#            "SELECT t.line_name, COUNT(*) as delay_count FROM trips t JOIN stop_events se ON t.trip_id = se.trip_id WHERE se.actual > se.scheduled + interval '2 minutes' GROUP BY t.line_name"),
#     "Q9": ("Trips with 3+ delayed stops", 
#            "SELECT trip_id, COUNT(*) as delayed_stop_count FROM stop_events WHERE actual > scheduled + interval '2 minutes' GROUP BY trip_id HAVING COUNT(*) >= 3"),
#     "Q10": ("Stops with above-average ridership", 
#             "SELECT stop_name, SUM(passengers_on) as total_boardings FROM stop_events GROUP BY stop_name HAVING SUM(passengers_on) > (SELECT AVG(boardings) FROM (SELECT SUM(passengers_on) as boardings FROM stop_events GROUP BY stop_name) as sub)")
# }

# def run_queries(query_id, fmt):
#     conn = psycopg2.connect(host="db", database="transit", user="transit", password="transit123")
#     cur = conn.cursor(cursor_factory=RealDictCursor)
    
#     ids = QUERIES.keys() if query_id == "all" else [query_id]
#     all_results = []

#     for q_id in ids:
#         desc, sql = QUERIES[q_id]
#         cur.execute(sql)
#         res = cur.fetchall()
#         output = {"query": q_id, "description": desc, "results": res, "count": len(res)}
#         if fmt == "json":
#             all_results.append(output)
#         else:
#             print(f"\n--- {q_id}: {desc} ---")
#             for row in res: print(dict(row))

#     if fmt == "json":
#         print(json.dumps(all_results if query_id == "all" else all_results[0], indent=2, default=str))
    
#     cur.close()
#     conn.close()

# if __name__ == "__main__":
#     parser = argparse.ArgumentParser()
#     parser.add_argument('query')
#     parser.add_argument('--format', default='text')
#     args = parser.parse_args()
#     run_queries(args.query, args.format)




import psycopg2, json, argparse, sys
from psycopg2.extras import RealDictCursor

QUERIES = {
    "Q1": ("Route 20 stops in order", "SELECT stop_name, sequence, time_offset FROM line_stops WHERE line_name = 'Route 20' ORDER BY sequence"),
    "Q2": ("Morning rush trips (7-9 AM)", "SELECT trip_id, line_name, scheduled_departure FROM trips WHERE EXTRACT(HOUR FROM scheduled_departure) BETWEEN 7 AND 8"),
    "Q3": ("Transfer stops", "SELECT stop_name, COUNT(line_name) as line_count FROM line_stops GROUP BY stop_name HAVING COUNT(line_name) >= 2"),
    "Q4": ("Trip T0001 route", "SELECT stop_name, scheduled, actual FROM stop_events WHERE trip_id = 'T0001' ORDER BY scheduled"),
    "Q5": ("Routes serving Wilshire/Veteran & Le Conte/Broxton", "SELECT line_name FROM line_stops WHERE stop_name = 'Wilshire / Veteran' INTERSECT SELECT line_name FROM line_stops WHERE stop_name = 'Le Conte / Broxton'"),
    "Q6": ("Avg ridership by line", "SELECT t.line_name, AVG(se.passengers_on) as avg_passengers FROM trips t JOIN stop_events se ON t.trip_id = se.trip_id GROUP BY t.line_name"),
    "Q7": ("Top 10 busiest stops", "SELECT stop_name, SUM(passengers_on + passengers_off) as total_activity FROM stop_events GROUP BY stop_name ORDER BY total_activity DESC LIMIT 10"),
    "Q8": ("Delays > 2 min", "SELECT t.line_name, COUNT(*) as delay_count FROM trips t JOIN stop_events se ON t.trip_id = se.trip_id WHERE se.actual > se.scheduled + interval '2 minutes' GROUP BY t.line_name"),
    "Q9": ("Trips with 3+ delays", "SELECT trip_id, COUNT(*) as delayed_stop_count FROM stop_events WHERE actual > scheduled + interval '2 minutes' GROUP BY trip_id HAVING COUNT(*) >= 3"),
    "Q10": ("Above-average ridership stops", "SELECT stop_name, SUM(passengers_on) as total_boardings FROM stop_events GROUP BY stop_name HAVING SUM(passengers_on) > (SELECT AVG(b) FROM (SELECT SUM(passengers_on) as b FROM stop_events GROUP BY stop_name) s)")
}

def run(qid, fmt):
    conn = psycopg2.connect(host="db", database="transit", user="transit", password="transit123")
    cur = conn.cursor(cursor_factory=RealDictCursor)
    ids = QUERIES.keys() if qid == "all" else [qid]
    results = []
    for i in ids:
        cur.execute(QUERIES[i][1])
        res = cur.fetchall()
        data = {"query": i, "description": QUERIES[i][0], "results": res, "count": len(res)}
        if qid != "all" and fmt != "json": 
            print(f"\n--- {i} ---\n", json.dumps(res, indent=2, default=str))
        results.append(data)
    if fmt == "json":
        print(json.dumps(results if qid == "all" else results[0], indent=2, default=str))
    cur.close(); conn.close()

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument('query'); p.add_argument('--format', default='text')
    args = p.parse_args(); run(args.query, args.format)