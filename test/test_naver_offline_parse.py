import os
import sys
import json

# ✅ 모듈 경로 등록 (조아라 방식 동일)
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from crawler.naver_crawler import NaverWebnovelCrawler
from view.console_analysis_view import (
    show_analysis_progress,
    show_analysis_summary,
    show_analysis_preview,
    show_analysis_complete
)


def test_offline_parse():
    """저장된 HTML 파일을 이용한 네이버 오프라인 파싱 테스트"""

    # 🔹 단일 HTML 파일 사용
    html_path = os.path.join(os.path.dirname(__file__), "samples", "naver_sample1.html")

    # 1단계 ─ HTML 로드
    show_analysis_progress(stage=1, total=3)

    if not os.path.exists(html_path):
        print(f"테스트용 HTML 파일이 없습니다: {html_path}")
        return

    with open(html_path, "r", encoding="utf-8") as f:
        html_data = f.read()

    # 2단계 ─ 파싱
    show_analysis_progress(stage=2, total=3)

    crawler = NaverWebnovelCrawler("offline_test", save_html=False)
    crawler.parse([html_data])          # ← 네이버는 리스트로 넣어야 함
    data = crawler.extract_metrics()     # ← 콘솔 출력 포맷형 데이터 생성됨

    # JSON 저장
    out_dir = os.path.join(os.path.dirname(__file__), "outputs")
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "naver_offline_result.json")

    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    # 3단계 ─ 콘솔 출력
    show_analysis_progress(stage=3, total=3)
    show_analysis_summary(data)
    show_analysis_preview(data)
    show_analysis_complete()

    print(f"결과 저장 완료: {out_file}")


if __name__ == "__main__":
    test_offline_parse()
