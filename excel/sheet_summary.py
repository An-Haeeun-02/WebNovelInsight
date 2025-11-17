# excel/sheet_summary.py
from openpyxl.styles import Font

def write_summary(wb, data, prev_data=None):
    ws = wb.create_sheet("Summary")

    ws.append(["항목", "현재값", "이전값", "증감", "증감률(%)", "계산지표"])
    for cell in ws[1]:
        cell.font = Font(bold=True)

    total = data["total"]
    prev_total = prev_data["total"] if prev_data else {}

    def calc_diff(now, old):
        if now is None or old is None:
            return "", ""
        diff = now - old
        rate = f"{(diff / old * 100):.2f}%" if old else ""
        return diff, rate

    rows = [
        ("총 조회수", total["views"].get("provided"), prev_total.get("views", {}).get("provided")),
        ("총 좋아요수", total["likes"].get("provided"), prev_total.get("likes", {}).get("provided")),
        ("총 관작/관심수", total.get("interest"), prev_total.get("interest")),
        ("총 댓글수", total["comments"].get("provided"), prev_total.get("comments", {}).get("provided")),
    ]

    for item, now, old in rows:
        diff, rate = calc_diff(now, old)
        ws.append([item, now, old, diff, rate, ""])
