import pandas as pd
import matplotlib.pyplot as plt
from db import connect_db

def plot_graphs():

    conn=connect_db()

    query="""
    SELECT cpu_usage,
           memory_usage,
           bandwidth
    FROM metrics
    """

    df=pd.read_sql(query,conn)

    plt.figure(figsize=(10,5))

    plt.plot(df['cpu_usage'],label='CPU')

    plt.plot(df['memory_usage'],label='Memory')

    plt.plot(df['bandwidth'],label='Bandwidth')

    plt.legend()

    plt.title("Network Performance")

    plt.savefig("graphs/performance.png")

    plt.show()