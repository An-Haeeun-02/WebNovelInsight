# excel/sheet_log.py
import json
from datetime import datetime

def write_log(wb, data):
    """로그 시트 - 수집 기록 및 오류 로그 남김"""
    ws = wb["Log"] if "Log" in wb.sheetnames else wb.create_sheet("Log")

    # 헤더가 없으면 추가
    if ws.max_row == 1:
        ws.append(["시간", "메시지"])

    # 로그 메시지 생성
    message = f"데이터 수집 완료: {data.get('title')} ({data.get('platform')})"

    # ✅ dict를 JSON 문자열로 변환
    safe_data = json.dumps(data, ensure_ascii=False)

    ws.append([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), message])
    ws.append(["", safe_data[:32000]])  # 엑셀 셀 길이 제한 방지 (최대 32,000자)
