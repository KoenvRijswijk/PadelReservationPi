import os
import requests
import json
from datetime import datetime, timedelta
import subprocess
import schedule
import time
import logging
import sys

# Setting up logging with timestamps
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def fetch_and_check_dates():
    logging.info("Starting the fetch_and_check_dates function")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    url = 'https://code4u.nu/scheduler/get_data.php'
    logging.info("Sending request to URL: %s", url)
    
    response = requests.get(url, headers=headers)
    logging.info("Received response with status code: %d", response.status_code)

    try:
        data = response.json()
        logging.info("Successfully decoded JSON response")
    except json.JSONDecodeError:
        logging.error("Error decoding JSON response")
        logging.error(response.text)
        return

    logging.info("Received data: %s", data)

    target_date = datetime.now() + timedelta(days=9) #should be 9 days
    target_date_str = target_date.strftime('%Y-%m-%d')
    logging.info("Target date: %s", target_date_str)

    selected_entry = None
    for entry in data:
        try:
            booking_date = entry['booking_date'][:10]
        except TypeError as e:
            logging.error("Error accessing booking_date: %s", e)
            logging.error("Entry: %s", entry)
            continue

        if booking_date == target_date_str:
            selected_entry = entry
            break

    if selected_entry:
        booking_date = selected_entry['booking_date']
        booking_time = selected_entry['booking_time']

        date_obj = datetime.strptime(booking_date, '%Y-%m-%d %H:%M:%S')
        time_obj = datetime.strptime(booking_time, '%H:%M:%S')

        year = date_obj.year
        month = date_obj.month
        day = date_obj.day
        start_time_hh = time_obj.hour
        start_time_min = time_obj.minute

        logging.info("Year: %d, Month: %d, Day: %d, Hour: %d, Minute: %d", year, month, day, start_time_hh, start_time_min)

        try:
            logging.info("Running ReservationScheduler.py with parameters")
            subprocess.run(['python3', '/home/Koen/reservationtool_env/ReservationScheduler.py', str(year), str(month), str(day), str(start_time_hh), str(start_time_min)], check=True)
        except subprocess.CalledProcessError as e:
            logging.error("Subprocess failed with error: %s", e)
    else:
        logging.info("No bookings found for the date %s", target_date_str)
    
    sys.exit()
    

# Set the time for the script to run daily
schedule_time = "23:50:10"
schedule.every().day.at(schedule_time).do(fetch_and_check_dates)

logging.info("Scheduler loop started at %s", datetime.now().strftime('%H:%M:%S'))
while True:
    schedule.run_pending()
    time.sleep(1)
