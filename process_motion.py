import csv

# We define the filename of our sensor data
input_filename = "output.csv"

# This is where we will store our processed vectors
motion_vectors = []

# This list will temporarily hold values from 3 rows at a time
current_group = []

print(f"Reading and processing '{input_filename}'...")

# We open the CSV file to read the raw data
with open(input_filename, mode='r') as file:
    reader = csv.reader(file)
    
    # We iterate through each row in the CSV
    for row in reader:
        # Extract only the 7 numerical values (skip the first element which is the timestamp)
        # We convert them from strings to floating-point numbers
        numerical_values = [float(val) for val in row[1:8]]
        
        # Add these 7 values to our current group
        current_group.extend(numerical_values)
        
        # Once we have values from 3 rows (3 * 7 = 21 values), we process the group
        if len(current_group) == 21:
            processed_group = []
            
            # For each value in the group, we apply the transformation and clipping
            for value in current_group:
                # Formula: (value * 1000) + 12000
                # This shifts and scales our data into a larger, positive range
                transformed = int((value * 1000) + 12000)
                
                # 'Clipping' ensures no number goes outside our 0 to 24,000 range
                clipped = max(0, min(24000, transformed))
                
                processed_group.append(clipped)
            
            # Store the processed group of 21 values into our final list
            motion_vectors.append(processed_group)
            
            # Clear the current group to start fresh for the next 3 rows
            current_group = []

# Print out the results for the first group to see how it looks
if motion_vectors:
    print("\nFirst processed motion vector (set of 21 values):")
    print(motion_vectors[0])
    print(f"\nTotal motion vectors created: {len(motion_vectors)}")

# --- WHY THIS WORKS FOR AI ---
# Sensor data is often "messy" because it contains small decimal values, 
# negatives, and different ranges. AI models often process data better when 
# it's in a consistent, positive, and larger numerical range (like 0 to 24,000).
# By scaling and shifting the values, we turn abstract motion into 
# "high-contrast" numerical patterns that an AI can easily recognize and 
# learn from, similar to how digital images are made of pixel values (0-255).
