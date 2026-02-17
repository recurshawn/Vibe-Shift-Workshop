import csv
import random
from datetime import datetime

# This is the name of the file we will create
filename = "output.csv"

# This part tells the computer how many rows of data to create
num_rows = 100

print(f"Generating {num_rows} rows of sensor data...")

# We open (or create) the file 'output.csv' to write our data into it
with open(filename, mode='w', newline='') as file:
    # We create a 'writer' object that helps us format the data correctly for CSV
    writer = csv.writer(file)

    # We loop 100 times to create each row of data
    for _ in range(num_rows):
        # Get the current time for the timestamp
        timestamp = datetime.now().isoformat()
        
        # Generate 6 random decimal values between -2.0 and 2.0
        # These represent motion sensors like accelerometers
        motion_values = [round(random.uniform(-2.0, 2.0), 4) for _ in range(6)]
        
        # Generate the 7th value: an integer between 60 and 70
        heart_rate_value = random.randint(60, 70)
        
        # Combine everything into one row: [timestamp, v1, v2, v3, v4, v5, v6, v7]
        row = [timestamp] + motion_values + [heart_rate_value]
        
        # Write the row to our file
        writer.writerow(row)

print(f"Done! Created '{filename}' with {num_rows} rows of data.")
