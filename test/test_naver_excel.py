# test/test_naver_excel.py
import os, sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import init_env
import time
from crawler.naver_crawler import NaverWebnovelCrawler
from excel.excel_writer import ExcelWriter
from view.console_analysis_view import (
    show_analysis_progress,
    show_analysis_complete,
    show_analysis_summary,
    show_analysis_preview,
)


def main():
    print("==================================================")
    print("📗 네이버 웹소설 작품 엑셀 저장 테스트 (with 분석 출력)")
    print("==================================================")

    url = input("네이버 작품 링크를 입력하세요: ").strip()
    if not url.startswith("https://novel.naver.com/"):
        print("❌ 올바른 네이버 작품 링크가 아닙니다.")
        return

    print(f"[INFO] 입력된 URL: {url}")
    total_stages = 4

    # ─────────────────────────────────────────────
    show_analysis_progress(1, total_stages)
    crawler = NaverWebnovelCrawler(url)
    html_pages = crawler.fetch()

    # ─────────────────────────────────────────────
    show_analysis_progress(2, total_stages)
    crawler.parse(html_pages)
    data = crawler.extract_metrics()

    # ─────────────────────────────────────────────
    show_analysis_progress(3, total_stages)
    show_analysis_summary(data)
    show_analysis_preview(data)
    time.sleep(0.5)

    # ─────────────────────────────────────────────
    show_analysis_progress(4, total_stages)
    writer = ExcelWriter(data)
    saved_path = writer.save()

    # 완료 표시
    show_analysis_complete()
    print(f"✅ 엑셀 파일이 생성되었습니다: {saved_path}")
    print("==================================================")


if __name__ == "__main__":
    main()
