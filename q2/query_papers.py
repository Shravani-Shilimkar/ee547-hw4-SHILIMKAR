import boto3, json, sys, time
from boto3.dynamodb.conditions import Key

def query(table, q_type, params):
    start = time.time()
    if q_type == "recent":
        res = table.query(KeyConditionExpression=Key('PK').eq(f"CATEGORY#{params['cat']}"), ScanIndexForward=False, Limit=params['limit'])
    elif q_type == "author":
        res = table.query(IndexName='AuthorIndex', KeyConditionExpression=Key('GSI1PK').eq(f"AUTHOR#{params['author']}"))
    elif q_type == "get":
        res = table.query(IndexName='PaperIdIndex', KeyConditionExpression=Key('arxiv_id').eq(params['id']))
    elif q_type == "daterange":
        res = table.query(KeyConditionExpression=Key('PK').eq(f"CATEGORY#{params['cat']}") & Key('SK').between(params['start'], params['end']))
    elif q_type == "keyword":
        res = table.query(IndexName='KeywordIndex', KeyConditionExpression=Key('GSI1PK').eq(f"KEYWORD#{params['kw']}"), Limit=params['limit'])

    print(json.dumps({
        "query_type": q_type,
        "results": [{k: v for k, v in i.items() if k in ['arxiv_id', 'title', 'authors', 'published', 'categories']} for i in res['Items']],
        "count": len(res['Items']),
        "execution_time_ms": int((time.time()-start)*1000)
    }, indent=2))

# if __name__ == "__main__":
#     # Logic to parse sys.argv and call query() goes here

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python query_papers.py <command> [args] [--table TABLE]")
        sys.exit(1)

    # 1. Parse table name (defaults to 'arxiv-papers')
    table_name = 'arxiv-papers'
    if '--table' in sys.argv:
        tbl_idx = sys.argv.index('--table')
        table_name = sys.argv[tbl_idx + 1]
        # Clean up sys.argv to make command parsing easier
        sys.argv.pop(tbl_idx + 1)
        sys.argv.pop(tbl_idx)

    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table(table_name)
    command = sys.argv[1]

    # 2. Map commands to parameters
    try:
        if command == "recent":
            # recent <category> [--limit 20]
            limit = 20
            if '--limit' in sys.argv:
                limit = int(sys.argv[sys.argv.index('--limit') + 1])
            query(table, "recent", {"cat": sys.argv[2], "limit": limit})

        elif command == "author":
            # author <author_name>
            query(table, "author", {"author": sys.argv[2]})

        elif command == "get":
            # get <arxiv_id>
            query(table, "get", {"id": sys.argv[2]})

        elif command == "daterange":
            # daterange <category> <start> <end>
            query(table, "daterange", {
                "cat": sys.argv[2], 
                "start": sys.argv[3], 
                "end": sys.argv[4]
            })

        elif command == "keyword":
            # keyword <keyword> [--limit 20]
            limit = 20
            if '--limit' in sys.argv:
                limit = int(sys.argv[sys.argv.index('--limit') + 1])
            query(table, "keyword", {"kw": sys.argv[2], "limit": limit})
        
        else:
            print(f"Unknown command: {command}")

    except IndexError:
        print(f"Error: Missing arguments for command '{command}'")