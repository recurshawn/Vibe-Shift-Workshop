# AI Sensor Art Project

This project generates simulated sensor data and will later convert it into AI-generated art.

## How to use:

### Step 1: Set up the environment
Open your terminal and run:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Run the sensor simulation
This creates a file named `output.csv` with 100 rows of data.
```bash
python3 simulate_sensors.py
```

### Data Details:
The script `simulate_sensors.py` generates:
- A timestamp (the exact time)
- 6 motion values (ranging from -2.0 to 2.0)
- 1 heart rate value (ranging from 60 to 70)
