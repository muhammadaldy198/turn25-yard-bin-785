import os
# One line, one route, one week.

# Writes the one-line plan to the gate file.
LINE = (
    "Spend $8 on a scoop, $5 bags, $6 bin brush, $4 disinfectant, $2 gloves; "
    "post $30 dog-yard cleanups with a $15 bin wash on Nextdoor today, "
    "do 3 houses/day for 6 days, net $785; if bookings stall, knock bins-only for $20."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
