import os
import sys
import json

# 프로젝트 루트 경로 등록
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from crawler.naver_crawler import NaverWebnovelCrawler
from view.console_analysis_view import (
    show_analysis_progress,
    show_analysis_summary,
    show_analysis_preview,
    show_analysis_complete
)


def test_live_crawl():
    """실제 네이버 웹소설 페이지를 크롤링하는 라이브 테스트"""

    # 테스트할 네이버 작품 URL
    novel_url = ""

    print("[INFO] NaverWebnovelCrawler 실시간 크롤링 테스트 시작")

    # 1단계 – fetch()
    show_analysis_progress(stage=1, total=3)

    crawler = NaverWebnovelCrawler(novel_url, save_html=True)
    html_pages = crawler.fetch()   # 실제 네이버 접속해서 HTML 수집

    # 2단계 – parse()
    show_analysis_progress(stage=2, total=3)
    crawler.parse(html_pages)
    data = crawler.extract_metrics()

    # JSON 저장
    out_dir = os.path.join(os.path.dirname(__file__), "outputs")
    os.makedirs(out_dir, exist_ok=True)
    output_path = os.path.join(out_dir, "naver_live_result.json")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    # 3단계 – 콘솔 출력
    show_analysis_progress(stage=3, total=3)
    show_analysis_summary(data)
    show_analysis_preview(data)
    show_analysis_complete()

    print(f"결과 저장 완료: {output_path}")


if __name__ == "__main__":
    test_live_crawl()
