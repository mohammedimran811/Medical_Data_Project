import pandas as pd
import mysql.connector
import os

# -------------------------
# 1. Create output folder
# -------------------------
output_dir = "exports"
os.makedirs(output_dir, exist_ok=True)

# -------------------------
# 2. Connect to REMOTE MySQL
# -------------------------
conn = mysql.connector.connect(
    host="18.136.157.135",
    port=3306,
    user="dm_team4",
    password="DM!$!Team!47@4!23&",
    database="project_medical_data_history"
)

# -------------------------
# 3. Get tables dynamically
# -------------------------
cursor = conn.cursor()
cursor.execute("SHOW TABLES;")
tables = [t[0] for t in cursor.fetchall()]

print("Tables found:", tables)

# -------------------------
# 4. Export each table
# -------------------------
for table in tables:
    print(f"Exporting {table}...")

    df = pd.read_sql(f"SELECT * FROM {table}", conn)

    file_path = os.path.join(output_dir, f"{table}.csv")
    df.to_csv(file_path, index=False)

    print(f"Exported: {file_path}")

# -------------------------
# 5. Close connection
# -------------------------
cursor.close()
conn.close()

print("🎉 All tables exported successfully!")