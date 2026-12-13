import os

LINE = "Sorry \u2014 your neighbour\u2019s microwave, all 14 of your devices, and my one blinking light agreed: your call was the sacrifice, so I clocked out mid-sentence at 4:47 PM."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
