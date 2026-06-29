import pandas as pd

from monitor import get_metrics
from alerts import check_alerts
from db import connect_db
from dashboard import plot_graphs
from reports import generate_report

devices = pd.read_csv("data/devices.csv")

conn = connect_db()

cursor = conn.cursor()

for index,row in devices.iterrows():

    cpu,memory,bandwidth = get_metrics()










    status = "UP"

    cursor.execute(
        """
        INSERT INTO metrics
        (device_id,cpu_usage,memory_usage,
         bandwidth,status)
        VALUES(%s,%s,%s,%s,%s)
        """,
        (
            index+1,
            cpu,
            memory,
            bandwidth,
            status
        )
    )

    conn.commit()

    print(f"\nDevice : {row['hostname']}")

    print(f"CPU    : {cpu}%")

    print(f"Memory : {memory}%")

    print(f"BW     : {bandwidth} Mbps")

    alerts = check_alerts(cpu,memory)

    if alerts:
        print("ALERTS:")
        for a in alerts:
            print(a)

print("\nMonitoring Complete")

generate_report()

plot_graphs()