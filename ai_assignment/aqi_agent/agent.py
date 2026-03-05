import csv

def calculate_aqi(pm25):
    if pm25 <= 50:
        return "Good"
    elif pm25 <= 100:
        return "Moderate"
    elif pm25 <= 200:
        return "Unhealthy"
    else:
        return "Hazardous"

with open("sensor_data.csv") as file:
    reader = csv.DictReader(file)

    for row in reader:
        pm25 = int(row["PM2.5"])
        aqi = calculate_aqi(pm25)
        print("PM2.5:", pm25, " AQI:", aqi)
