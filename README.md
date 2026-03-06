Problem 1 (PostgreSQL)

 1. Schema Design

The database uses a relational model to maintain strict data integrity across the transit network.

Primary Keys:
* `lines` & `stops`: Natural keys (`line_name`, `stop_name`).
* `stop_events`: Surrogate key (`event_id` SERIAL) to handle multiple arrivals at the same location.


Foreign Keys: Enforce many-to-one relationships (e.g., Many `trips` belong to one `line`).
* Composite Key: `line_stops` uses (`line_name`, `stop_name`) to prevent duplicate stop assignments on a single route.

 2. Constraints & Integrity

* Data Validation: `CHECK` constraints ensure `passengers_on/off` are never negative.
* Conflict Handling: Used `ON CONFLICT DO NOTHING` during the `stops` import to handle duplicate stop names in the source CSV without failing the load.
* Referential Integrity: `ON DELETE CASCADE` is utilized to maintain cleanup across related tables.

 3. Key Query Insights

Based on the `terminal_results.json` output:

* Busiest Hubs: Identified Vermont / 120th and 5th / Colorado as major transfer points serving multiple lines.
* Performance: Found 1,079 trips with significant delays (actual arrival > 2 mins after scheduled).
* High Ridership: Successfully filtered 154 stops that exceed the system-wide average boarding rate using subqueries and `HAVING` clauses.

 4. Setup

1. Start DB: `docker-compose up -d db`
2. Load Data: `docker-compose run --rm app python load_data.py --datadir /app/data`
3. Run Queries: `docker-compose run --rm app python queries.py all --format json`





Problem 2
# ArXiv Discovery System (DynamoDB)

 1. Schema Strategy
I utilized a Single-Table Design to ensure O(1) and O(log N) performance for all required access patterns. 
- Primary Key: `PK` (Partition Key) and `SK` (Sort Key).
- GSIs: Two Global Secondary Indexes were created to support searches by Author, Keyword, and ArXiv ID. I used Index Overloading to manage Authors and Keywords within the same physical GSI to optimize costs.



 2. Denormalization Analysis
- Denormalization Factor: 17.5x
- Reasoning: Each paper is "fanned out" into multiple items: one for each category, one for each author, and ten for the top extracted keywords. 
- Trade-off: This approach prioritizes Read Latency over Storage Efficiency. While it consumes more space and increases write complexity, it guarantees sub-second response times for high-scale searches.



 3. Supported Access Patterns
1. Recent in Category: Query Main Table by `PK=CATEGORY#<cat>` sorted by `SK`.
2. Search by Author: Query `AuthorIndex` GSI.
3. Search by Keyword: Query `KeywordIndex` GSI.
4. Get by ID: Query `PaperIdIndex` GSI.
5. Date Range: Query Main Table using `BETWEEN` operator on `SK`.

 4. Execution Instructions
1. Load Data:
   `python load_data.py papers.json arxiv-papers --region us-west-2`
2. Query Data:
   `python query_papers.py recent cs.LG --limit 5`
   `python query_papers.py author "George Stein"`
   `python query_papers.py keyword network`