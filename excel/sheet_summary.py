# excel/sheet_summary.py
from openpyxl import Workbook
from datetime import datetime

def write_summary(wb, data):
    """요약 시트 - 현재/이전 비교 + 증감/증감률 계산"""

    ws = wb["Summary"] if "Summary" in wb.sheetnames else wb.create_sheet("Summary")

    # 이전 Summary 시트에서 값을 읽기 (있을 경우)
    prev_values = {}
    if ws.max_row > 1:
        try:
            for row in ws.iter_rows(min_row=2, max_col=3, values_only=True):
                key, current_val, prev_val = row
                # 이전 Summary의 '현재값'을 이번 '이전값'으로 저장
                prev_values[key] = current_val
        except Exception:
            pass

    # 기존 내용 삭제
    ws.delete_rows(1, ws.max_row)

    # 헤더
    ws.append(["항목", "현재값", "이전값", "증감", "증감률(%)"])

    # 도우미 함수
    def _compare(current, previous):
        if previous is None:
            return current, "", ""
        try:
            diff = current - previous
            pct = (diff / previous * 100) if previous != 0 else 0
            sign = "+" if diff >= 0 else ""
            return current, f"{sign}{diff:,}", f"{sign}{pct:.2f}%"
        except Exception:
            return current, "", ""

    total = data.get("total", {})

    # 🔹 총 조회수
    current_val = total.get("views", {}).get("calculated") or total.get("views", {}).get("provided", 0)
    prev_val = prev_values.get("총 조회수")
    cur, diff, pct = _compare(current_val, prev_val)
    ws.append(["총 조회수", cur, prev_val or "", diff, pct])

    # 🔹 총 좋아요수
    current_val = total.get("likes", {}).get("calculated") or total.get("likes", {}).get("provided", 0)
    prev_val = prev_values.get("총 좋아요수")
    cur, diff, pct = _compare(current_val, prev_val)
    ws.append(["총 좋아요수", cur, prev_val or "", diff, pct])

    # 🔹 총 관작/관심수
    current_val = total.get("interest", 0)
    prev_val = prev_values.get("총 관작/관심수")
    cur, diff, pct = _compare(current_val, prev_val)
    ws.append(["총 관작/관심수", cur, prev_val or "", diff, pct])

    # 🔹 총 댓글수
    current_val = total.get("comments", {}).get("calculated") or total.get("comments", {}).get("provided", 0)
    prev_val = prev_values.get("총 댓글수")
    cur, diff, pct = _compare(current_val, prev_val)
    ws.append(["총 댓글수", cur, prev_val or "", diff, pct])

    # 🔹 별점 평균
    current_val = total.get("rating", 0)
    prev_val = prev_values.get("별점 평균")
    cur, diff, pct = _compare(current_val, prev_val)
    ws.append(["별점 평균", cur, prev_val or "", diff, pct])

    # 🔹 리뷰 수 (네이버만)
    current_val = total.get("reviews", 0)
    prev_val = prev_values.get("리뷰 수")
    cur, diff, pct = _compare(current_val, prev_val)
    ws.append(["리뷰 수", cur, prev_val or "", diff, pct])

    # 최종 시각
    ws.append([])
    ws.append(["마지막 갱신 시각", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
