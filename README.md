# Padel Reservation via Raspberry Pi

This project automates the reservation process for padel courts using a Python script running on a Raspberry Pi. The script uses Selenium to interact with the reservation system and can be scheduled to run automatically via a cron job.

## Requirements

- Raspberry Pi with Raspbian OS installed
- Python installed (with Selenium)
- ChromeDriver for Selenium

## Installation

1. **Clone the repository:**
    ```bash
    git clone https://github.com/yourusername/padel-reservation.git
    cd padelreservation_env
    ```

2. **Install the required Python packages in your running folder (eg: /home/Koen/reservationtool_env)0**
    ```bash
    pip install python 
    ```
    **Please note: the script runs via a folder, instal python there (my folder was: /home/Koen/reservationtool_env) You will see the reference in more files, so set it all to your correct folder. **

3. **Download and install ChromeDriver:**
    ```bash
    wget https://chromedriver.storage.googleapis.com/your-version/chromedriver_linux64.zip
    unzip chromedriver_linux64.zip
    sudo mv chromedriver /usr/local/bin/
    ```

## Configuration

1. **Adjust the coding variables for login and reservation details:**

    Open the script `reservation_script.py` and modify the following variables:
    ```python
    # Example variables to set
    USERNAME = 'your_username'
    PASSWORD = 'your_password'
    RESERVATION_URL = 'https://example.com/reservation'
    ```

2. **Make sure to provide accurate details for your login credentials and any other necessary data for the reservation process.**

## Running the Script

### Manually

Run the script manually with the following command:
```bash
python reservation_script.py

Automatically via Cron Job
Navigate to the project directory:

bash
cd /path/to/your/project
Open the crontab file:

bash
crontab -e
Add a new cron job to run the script at the desired time:

bash
# Example: Run the script every day at 8:00 AM
0 8 * * * cd /path/to/your/project && /usr/bin/python3 reservation_script.py
Save and exit the crontab editor.

KOEN:
step1: source /home/Koen/reservationtool_env/bin/activate
step2: contab -e
step3: 50 23 * * * /bin/bash /home/Koen/reservationtool_env/run_get_dates.sh >> /home/Koen/reservationtool_env/get_dates.log 2>&1 >> /home/Koen/reservationtool_env/get_dates.log 2>&1
tip:
ctrl+o save  crontab (press enter)
ctrl-x leave crontab
see log file for errors !!
:-D

