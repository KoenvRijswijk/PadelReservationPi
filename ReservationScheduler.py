import sys
import time
import logging
import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import WebDriverException, NoSuchElementException
from selenium.webdriver.support.ui import Select
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.options import Options


# Setting up logging with timestamps
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def wait_until(target_time):
    while datetime.datetime.now() < target_time:
        time.sleep(0.5)

def MakeReservation(my_username, my_password, year, month, day, start_time_hh, start_time_min, end_time_hh, end_time_min, order):
    logging.info("Making reservation started")
    logging.info(" for slot: Year: %d, Month: %d, Day: %d, Hour: %d, Minute: %d", year, month, day, start_time_hh, start_time_min)
    
    date = f"{year}-{month:02d}-{day:02d}"
    date_time_start = datetime.datetime(year, month, day, start_time_hh, start_time_min, 0)
    date_time_end = datetime.datetime(year, month, day, end_time_hh, end_time_min, 0)
    
    # Define the local time (CET)
    local_time = datetime.datetime(year, month, day, start_time_hh, start_time_min, 0)
    # Define UTC offset for CET (UTC+1)
    utc_offset = datetime.timedelta(hours=1)
    # Convert local time to UTC by subtracting the offset
    utc_time = local_time - utc_offset

    # Calculate the Unix timestamp
    unix_timestamp = int(utc_time.timestamp())

    logging.info(f"Local CET Time: {local_time}")
    #logging.info(f"UTC Time: {utc_time}")
    logging.info(f"Unix Timestamp: {unix_timestamp}")

    
    options = Options()
    options.headless = True
    options.set_preference("permissions.default.image", 2)
    options.set_preference("dom.ipc.plugins.enabled.libflashplayer.so", "false")

    # Create a Service instance with the geckodriver executable
    service = Service(GeckoDriverManager().install())
    logging.info(f"Using geckodriver from: {service.path}")

    # Explicitly set the service path to the system-wide installation
    service = Service("/usr/local/bin/geckodriver")
    driver = webdriver.Firefox(options=options, service=service)

    logging.info("Opened the website")
    try:
        driver.get("https://mypadelclubnijmegen.baanreserveren.nl")
        username = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, "username")))
        password = driver.find_element(By.NAME, "password")
        username.send_keys(my_username)
        password.send_keys(my_password)
        password.send_keys(Keys.RETURN)
        logging.info("Logged in successfully")
        
        time.sleep(3)
        # Save cookies after login 
        cookies = driver.get_cookies() 
        logging.info(f"Saved cookies: {cookies}")
        
    except Exception as e:
        logging.error(f"An error occurred during login: {e}")
        driver.quit()
        return
        
    # Calculate the target time for 00:00:01 the next day
    now = datetime.datetime.now()
    if now.hour >= 23:
        target_time = datetime.datetime.combine(datetime.date.today() + datetime.timedelta(days=1), datetime.time(0, 0, 1))  # delta days=1 and 0,0,1
        logging.info("Waiting until after 00:00:01")
    else:
        target_time = datetime.datetime.combine(datetime.date.today(), datetime.time(0, 0, 1))
    wait_until(target_time)

    # Now navigate to the reservation page
    logging.info("Starting the reservation process")
    driver.get(f"https://mypadelclubnijmegen.baanreserveren.nl/reservations/{date}/sport/1246")
    logging.info("Navigated to reservations page")
    time.sleep(1.5)

    # Add cookies back to maintain the session 
    for cookie in cookies: 
        driver.add_cookie(cookie) 
        driver.refresh()

    court_ids = [4293, 4299, 4300, 4301, 4302, 4303]
    court_ids = [court_ids[i-1] for i in order]
    start_timestamp = int(date_time_start.timestamp())
    end_timestamp = int(date_time_end.timestamp())
    court_available = False
    start_time = time.time()
    logging.info("Timeslot: %d, Month: %d, Day: %d, Hour: %d, Minute: %d", year, month, day, start_time_hh, start_time_min)
    logging.info(f"start_timestamp: {start_timestamp} ")

    for timestamp in range(start_timestamp, end_timestamp, 1800):
        logging.info(f"timestamp in url: {timestamp}")
        for court_id in court_ids:
            court_url = "https://mypadelclubnijmegen.baanreserveren.nl/reservations/make/{}/{}".format(court_id, timestamp)
            try:
                driver.get(court_url)
                end_time_select = WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.NAME, "end_time")))
                select = Select(end_time_select)
                try:
                    select.select_by_index(1)
                except (NoSuchElementException, WebDriverException) as e:
                    logging.error(f"Error selecting end time: {e}")
                    continue

                for player_id in ["players[2]", "players[3]", "players[4]"]:
                    player_dropdown = Select(WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.NAME, player_id))))
                    player_dropdown.select_by_index(1)

                continue_button = WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.ID, '__make_submit')))
                continue_button.click()
                time.sleep(1.5)

                form = driver.find_element(By.XPATH, '//form[@action="/reservations/confirm"]')
                if "prata" in my_username:
                    confirm_button = form.find_element(By.XPATH, '//input[@value="Confirm"]')
                else:
                    confirm_button = form.find_element(By.XPATH, '//input[@value="Bevestigen"]')
                confirm_button.click()

                logging.info(f"Court {court_id} is available at timestamp {timestamp}!")
                court_available = True
                break

            except Exception as e:
                logging.error(f"Court {court_id} is not available at timestamp {timestamp}: {e}")
                continue

        if court_available:
            break

    if not court_available:
        logging.info("No courts are available within the specified time range.")
        elapsed_time = time.time() - start_time
        logging.info(f"Total time: {elapsed_time} seconds")

    time.sleep(10)
    driver.quit()
    logging.info("Browser closed")
    return court_available

def main():
    if len(sys.argv) != 6:
        logging.error("Invalid number of arguments")
        sys.exit(1)

    year = int(sys.argv[1])
    month = int(sys.argv[2])
    day = int(sys.argv[3])
    start_time_hh = int(sys.argv[4])
    start_time_min = int(sys.argv[5])

    my_username = "koenvrijswijk@gmail.com"
    my_password = "Bonsai!11"
    end_time_hh = (start_time_hh + 2) % 24
    end_time_min = 0
    order = [5, 6, 4, 3, 2, 1]  # Courts order of preference

    MakeReservation(my_username, my_password, year, month, day, start_time_hh, start_time_min, end_time_hh, end_time_min, order)

if __name__ == "__main__":
    main()
