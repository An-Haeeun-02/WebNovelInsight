# excel/sheet_raw_data.py
import json

def write_raw_data(wb, data):
    ws = wb["Raw Data"] if "Raw Data" in wb.sheetnames else wb.create_sheet("Raw Data")
    ws.append([data["timestamp"], json.dumps(data, ensure_ascii=False)])
