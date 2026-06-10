import mysql.connector
import csv
import os

# ====== DB CONNECTION ======
conn = mysql.connector.connect(
    host="18.136.157.135",   # or localhost if Docker
    user="dm_team4",
    password="DM!$!Team!47@4!23&",
    database="project_medical_data_history"
)

cursor = conn.cursor()

# ====== CREATE OUTPUT FOLDER ======
os.makedirs("query_results", exist_ok=True)

# ====== LOAD SQL FILE ======
with open("sql_queries.sql", "r", encoding="utf-8") as f:
    sql_script = f.read()

# Split queries by ;
queries = [q.strip() for q in sql_script.split(";") if q.strip()]

# ====== RUN EACH QUERY ======
for i, query in enumerate(queries, 1):
    try:
        cursor.execute(query)
        rows = cursor.fetchall()

        filename = f"query_results/q{i:02d}.csv"

        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(rows)

        print(f"Saved: {filename}")

    except Exception as e:
        print(f"Query {i} failed: {e}")

cursor.close()
conn.close()