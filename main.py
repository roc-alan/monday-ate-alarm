# Monday excuse entry.
import os

LINE = (
    "Monday ate my alarm, hid my keys in yesterday's jeans, and promoted "
    "my coffee to a floor decoration — I'm en route, just negotiating "
    "with the universe."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
