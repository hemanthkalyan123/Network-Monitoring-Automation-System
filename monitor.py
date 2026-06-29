import random

def get_metrics():

    cpu = round(random.uniform(10,95),2)

    memory = round(random.uniform(20,90),2)

    bandwidth = round(random.uniform(50,1000),2)

    return cpu,memory,bandwidth