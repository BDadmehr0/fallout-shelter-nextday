import subprocess
from datetime import datetime, timedelta
import time

current_date = datetime.today()

for i in range(1, 8):
    new_date = current_date + timedelta(days=i)

    formatted_date = new_date.strftime("%m-%d-%y")

    subprocess.run(
        f'date {formatted_date}',
        shell=True
    )

    print("System date set to:", new_date.strftime("%m/%d/%Y"))
    i = input("Press Enter to continue to the next date...")
