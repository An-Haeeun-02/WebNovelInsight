# excel/metric_calculator.py
from datetime import datetime, timedelta

def calculate_metrics(data, prev_data=None):
    """현재 수집 데이터 기준으로 계산 지표 생성"""
    total = data.get("total", {})
    episodes = data.get("episodes", [])
    metrics = {}

    # ───────────────────────────────
    # 1️⃣ 유입건수
    now_views = total["views"].get("provided") or total["views"].get("calculated", 0)
    prev_views = None

    # 하루 전 데이터의 조회수 찾기
    if prev_data and "Raw Data" in prev_data:
        one_day_ago = (datetime.now() - timedelta(days=1)).date()
        for entry in prev_data["Raw Data"]:
            ts = datetime.fromisoformat(entry["timestamp"]).date()
            if ts == one_day_ago:
                prev_views = entry["total"]["views"].get("provided") or entry["total"]["views"].get("calculated")
                break
    elif prev_data and "total" in prev_data:
        prev_views = prev_data["total"]["views"].get("provided")

    metrics["유입건수"] = now_views - prev_views if prev_views else None

    # ───────────────────────────────
    # 2️⃣ 1화탈락률
    if len(episodes) >= 2 and episodes[0]["views"]:
        metrics["1화탈락률"] = round(episodes[1]["views"] / episodes[0]["views"], 4)
    else:
        metrics["1화탈락률"] = None

    # ───────────────────────────────
    # 3️⃣ 연독률
    if len(episodes) >= 6:
        total_views = sum(ep["views"] for ep in episodes)
        first3 = sum(ep["views"] for ep in episodes[:3])
        last3 = sum(ep["views"] for ep in episodes[-3:])
        middle_avg = (total_views - first3 - last3) / (len(episodes) - 6)
        metrics["연독률"] = round(middle_avg / episodes[3]["views"], 4)
    else:
        metrics["연독률"] = None

    # ───────────────────────────────
    # 4️⃣ 관작 전환률
    if total.get("interest") and len(episodes) >= 1 and episodes[0]["views"]:
        metrics["관작전환률"] = round(total["interest"] / episodes[0]["views"], 4)
    else:
        metrics["관작전환률"] = None

    return metrics
