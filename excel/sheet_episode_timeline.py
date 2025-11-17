# excel/sheet_episode_timeline.py
from datetime import datetime

def write_episode_timeline(wb, data):
    ws = wb["Episode Timeline"] if "Episode Timeline" in wb.sheetnames else wb.create_sheet("Episode Timeline")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    if ws.max_row == 1:
        ws.append(["회차", timestamp])
    else:
        ws.cell(row=1, column=ws.max_column + 1).value = timestamp

    for ep in data["episodes"]:
        row = None
        for r in range(2, ws.max_row + 1):
            if ws.cell(r, 1).value == ep["title"]:
                row = r
                break
        if not row:
            row = ws.max_row + 1
            ws.cell(row, 1, ep["title"])
        ws.cell(row, ws.max_column, ep["views"])
