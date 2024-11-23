#!/bin/bash
source /home/Koen/reservationtool_env/bin/activate
export PATH=$PATH:/usr/local/bin:/home/Koen/.local/bin
export DISPLAY=:0  # Necessary for headless browser
python /home/Koen/reservationtool_env/get_dates.py
