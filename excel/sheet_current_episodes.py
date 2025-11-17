# excel/sheet_current_episodes.py
from openpyxl.styles import Font

def write_current_episodes(wb, data, prev_data=None):
    ws = wb.create_sheet("Current Episodes")
    ws.append(["회차", "회차 제목", "현재 조회수", "이전 조회수", "증감", "좋아요", "댓글", "별점"])
    for cell in ws[1]:
        cell.font = Font(bold=True)

    prev_episodes = {ep["title"]: ep for ep in prev_data["episodes"]} if prev_data else {}

    for i, ep in enumerate(data["episodes"], start=1):
        prev_ep = prev_episodes.get(ep["title"], {})
        prev_views = prev_ep.get("views", 0)
        diff = ep["views"] - prev_views
        ws.append([
            i,
            ep["title"],
            ep["views"],
            prev_views,
            diff,
            ep.get("likes", ""),
            ep.get("comments", ""),
            ep.get("rating", "")
        ])
