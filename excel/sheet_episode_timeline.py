# excel/sheet_episode_timeline.py
import re
from datetime import datetime

def write_episode_timeline(wb, data):
    ws = wb["Episode Timeline"] if "Episode Timeline" in wb.sheetnames else wb.create_sheet("Episode Timeline")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    # ───── 헤더 (회차 / 항목 분리)
    if ws.max_row < 1:
        ws.append(["회차", "항목", timestamp])
    else:
        ws.cell(row=1, column=ws.max_column + 1).value = timestamp

    # ───── 회차 번호 추출 함수
    def extract_episode_number(title):
        match = re.search(r"\d+", title)
        return int(match.group()) if match else 0

    # ───── 정렬: 1화부터 순서대로
    episodes = sorted(
        data.get("episodes", []),
        key=lambda e: extract_episode_number(e.get("title", ""))
    )

    # ───── 항목별 데이터 기록
    for ep in episodes:
        title = ep.get("title", "").strip()
        ep_num = f"{extract_episode_number(title)} 화" if extract_episode_number(title) else title

        metrics = [
            ("조회수", ep.get("views", 0)),
            ("좋아요", ep.get("likes", 0)),
            ("관작", ep.get("interest", 0)),
            ("댓글수", ep.get("comments", 0))
        ]

        # 별점(네이버)
        if "rating" in ep and ep["rating"] not in [None, 0]:
            metrics.append(("별점", ep["rating"]))

        # 기존 행이 있으면 갱신, 없으면 추가
        for metric_name, value in metrics:
            if value is None:
                continue

            found_row = None
            for r in range(2, ws.max_row + 1):
                if ws.cell(r, 1).value == ep_num and ws.cell(r, 2).value == metric_name:
                    found_row = r
                    break

            if found_row:
                ws.cell(found_row, ws.max_column, value)
            else:
                ws.append([ep_num, metric_name, value])
