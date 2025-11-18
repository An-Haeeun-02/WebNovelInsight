import re
from openpyxl import Workbook

def write_current_episodes(wb, data):
    ws = wb["Current Episodes"] if "Current Episodes" in wb.sheetnames else wb.create_sheet("Current Episodes")

    # 이전값 백업
    prev_values = {}
    if ws.max_row > 1:
        try:
            for row in ws.iter_rows(min_row=2, values_only=True):
                title = str(row[0]).strip()
                prev_values[title] = {
                    "views": row[1],
                    "likes": row[4],
                    "interest": row[7],
                    "comments": row[10],
                    "rating": row[13],
                }
        except Exception:
            pass

    # 초기화
    ws.delete_rows(1, ws.max_row)
    ws.append([
        "회차",
        "현재 조회수", "이전 조회수", "증감(조회수)",
        "현재 좋아요", "이전 좋아요", "증감(좋아요)",
        "현재 관작", "이전 관작", "증감(관작)",
        "현재 댓글", "이전 댓글", "증감(댓글)",
        "현재 별점", "이전 별점", "증감(별점)"
    ])

    # 🔹 회차 번호 추출 함수
    def extract_episode_number(title):
        match = re.search(r"\d+", title)
        return int(match.group()) if match else 0

    # 🔹 회차 정렬 (숫자 기준 오름차순)
    episodes = sorted(
        data.get("episodes", []),
        key=lambda e: extract_episode_number(e.get("title", ""))
    )

    # 비교 함수
    def _compare(curr, prev):
        if prev is None:
            return curr, "", ""
        diff = curr - prev
        sign = "+" if diff >= 0 else ""
        return curr, prev, f"{sign}{diff}"

    # 데이터 채우기
    for ep in episodes:
        title = ep.get("title", "Untitled").strip()
        prev = prev_values.get(title, {})

        views = ep.get("views", 0)
        likes = ep.get("likes", 0)
        interest = ep.get("interest", 0)
        comments = ep.get("comments", 0)
        rating = ep.get("rating", 0)

        pv, pl, pi, pc, pr = (
            prev.get("views"), prev.get("likes"), prev.get("interest"),
            prev.get("comments"), prev.get("rating")
        )

        cur_v, pre_v, diff_v = _compare(views, pv)
        cur_l, pre_l, diff_l = _compare(likes, pl)
        cur_i, pre_i, diff_i = _compare(interest, pi)
        cur_c, pre_c, diff_c = _compare(comments, pc)
        cur_r, pre_r, diff_r = _compare(rating, pr)

        ws.append([
            title,
            cur_v, pre_v or "", diff_v,
            cur_l, pre_l or "", diff_l,
            cur_i, pre_i or "", diff_i,
            cur_c, pre_c or "", diff_c,
            cur_r, pre_r or "", diff_r
        ])
