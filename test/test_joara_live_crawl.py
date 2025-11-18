# test/test_joara_live_crawl.py
import sys, os, json
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from crawler.joara_crawler import JoaraCrawler
from view.console_error_view import show_info, show_error
from view.console_analysis_view import show_analysis_summary, show_analysis_preview

TEST_URL = "https://www.joara.com/book/1843062"

def main():
    show_info("JoaraCrawler 실시간 테스트 시작")

    crawler = JoaraCrawler(TEST_URL, save_html=True)
    try:
        data = crawler.run()
    except Exception as e:
        show_error(f"크롤링 중 오류 발생: {e}")
        return

    # 결과 출력
    show_analysis_summary(data)
    show_analysis_preview(data)

    # 저장
    output_dir = os.path.join("test", "outputs")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "joara_live_result.json")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    show_info(f"결과 저장 완료: {output_path}")

if __name__ == "__main__":
    main()
