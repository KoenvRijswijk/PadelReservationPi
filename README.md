# PadelReservationPi
Padel Reservation via Rasberry Pi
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
    cd padel-reservation
    ```

2. **Install the required Python packages:**
    ```bash
    pip install -r requirements.txt
    python
    ```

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
Open the crontab file:

bash
crontab -e
Add a new cron job to run the script at the desired time:

bash - 
# Example: Run the script every day at 8:00 AM
0 8 * * * cd /path/to/your/project && /usr/bin/python3 reservation_script.py
Save and exit the crontab editor.

Additional Notes
Error Handling: Make sure to implement error handling in your script to manage situations like website downtime or incorrect login credentials.
Logging: Implement logging to keep track of the script's execution and for debugging purposes. You can use Python's built-in logging module to log important events and errors.

License
This project is licensed under the MIT License. See the LICENSE file for more details.

Contributing
Feel free to open issues or submit pull requests to contribute to this project.

Contact
For any questions or support, please contact [your_email@example.com].
