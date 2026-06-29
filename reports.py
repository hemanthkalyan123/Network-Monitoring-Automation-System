from db import connect_db

def generate_report():

    conn=connect_db()

    cursor=conn.cursor()

    cursor.execute("""
    SELECT AVG(cpu_usage),
           AVG(memory_usage),
           AVG(bandwidth)
    FROM metrics
    """)

    result=cursor.fetchone()

    print("\n===== DAILY REPORT =====")

    print(f"Average CPU      : {result[0]:.2f}%")

    print(f"Average Memory   : {result[1]:.2f}%")

    print(f"Average Bandwidth: {result[2]:.2f} Mbps")