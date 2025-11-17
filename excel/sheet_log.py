# excel/sheet_log.py
from datetime import datetime

def write_log(wb, message="데이터 수집 완료"):
    ws = wb["Log"] if "Log" in wb.sheetnames else wb.create_sheet("Log")
    ws.append([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), message])
