"""Write the one-line fridge entry to /output/entry.txt."""
import os

ENTRY = 'At midnight I open the fridge like it owes me answers, and all it shows me is the leftover rice, judging me for expecting a different life than the one I had at dinner.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
