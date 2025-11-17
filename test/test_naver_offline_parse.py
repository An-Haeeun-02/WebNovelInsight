# test/test_naver_offline_parse.py
import sys, os, json
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from crawler.naver_crawler import NaverWebnovelCrawler
from view.console_error_view import show_info, show_error
from view.console_analysis_view import show_analysis_summary, show_analysis_preview

# 오프라인 HTML 파일 경로
SAMPLE_HTML_PATH = os.path.join("test", "samples", "naver_sample1.html")

def main():
    show_info("NaverWebnovelCrawler 오프라인 파싱 테스트 시작")

    # HTML 파일 불러오기
    if not os.path.exists(SAMPLE_HTML_PATH):
        show_error(f"샘플 파일을 찾을 수 없습니다: {SAMPLE_HTML_PATH}")
        return

    with open(SAMPLE_HTML_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    # 크롤러 실행
    crawler = NaverWebnovelCrawler("")
    try:
        crawler.parse(html)
        data = crawler.extract_metrics()
    except Exception as e:
        show_error(f"HTML 파싱 중 오류 발생: {e}")
        return

    # 분석 결과 요약 출력
    show_analysis_summary(data)
    show_analysis_preview(data)

    # 결과 저장
    output_dir = os.path.join("test", "outputs")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "naver_offline_result.json")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    show_info(f"결과 저장 완료: {output_path}")

if __name__ == "__main__":
    main()
