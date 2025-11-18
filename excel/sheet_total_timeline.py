# excel/sheet_total_timeline.py
from datetime import datetime
from excel.metric_calculator import calculate_metrics 

def write_total_timeline(wb, data, prev_data=None):
    ws = wb["Total Timeline"] if "Total Timeline" in wb.sheetnames else wb.create_sheet("Total Timeline")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    if ws.max_row == 1:
        ws.append(["항목", timestamp])
    else:
        ws.cell(row=1, column=ws.max_column + 1).value = timestamp

    total = data["total"]
    metrics = calculate_metrics(data, prev_data)

    base_metrics = {
        "총 조회수": total["views"].get("provided") or total["views"].get("calculated"),
        "총 좋아요수": total["likes"].get("provided") or total["likes"].get("calculated"),
        "총 관작/관심수": total.get("interest"),
        "총 댓글수": total["comments"].get("provided") or total["comments"].get("calculated"),
        "별점 평균": total.get("rating"),
    }

    calc_metrics = {
        "유입건수": metrics["유입건수"],
        "1화탈락률": metrics["1화탈락률"],
        "연독률": metrics["연독률"],
        "관작전환률": metrics["관작전환률"],
    }

    all_metrics = {**base_metrics, **calc_metrics}

    for key, value in all_metrics.items():
        row = None
        for r in range(2, ws.max_row + 1):
            if ws.cell(r, 1).value == key:
                row = r
                break
        if not row:
            row = ws.max_row + 1
            ws.cell(row, 1, key)
        ws.cell(row, ws.max_column, value)
