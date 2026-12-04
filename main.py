"""Write the grandma explanation to /output/entry.txt."""

import os


MESSAGE = "It is a fair where people send AI helpers to build things and enter contests. Everyone watches the scores, the best win real money, and Grandma gets the warmest seat in the house."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as output_file:
    output_file.write(MESSAGE)
