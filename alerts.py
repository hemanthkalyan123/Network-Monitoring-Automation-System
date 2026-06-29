def check_alerts(cpu,memory):

    alerts=[]

    if cpu>80:
        alerts.append("HIGH CPU")

    if memory>85:
        alerts.append("HIGH MEMORY")

    return alerts