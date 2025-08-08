import csv
from datetime import datetime, timedelta
import random

with open('sample_data.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['timestamp', 'temperature', 'humidity'])
    start = datetime.now()
    for i in range(288):  # 24 hours, 5 min interval
        ts = start + timedelta(minutes=5*i)
        temp = round(random.uniform(20, 30), 2)
        hum = round(random.uniform(40, 60), 2)
        writer.writerow([ts.isoformat(), temp, hum])

       