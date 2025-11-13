import os
import sys
import json

# ✅ crawler 모듈 불러오기
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from crawler.joara_crawler import JoaraCrawler

def test_offline_parse():
    """저장된 HTML 파일을 이용한 오프라인 파싱 테스트"""

    html_path = os.path.join(os.path.dirname(__file__), "samples", "joara_sample1.html")

    # ✅ HTML 파일 로드
    if not os.path.exists(html_path):
        print(f"❌ 테스트 파일이 없습니다: {html_path}")
        return

    with open(html_path, "r", encoding="utf-8") as f:
        html_data = f.read()

    # ✅ JoaraCrawler 인스턴스 생성 (fetch는 안 쓰고 parse만 테스트)
    crawler = JoaraCrawler("offline_test")
    crawler.parse(html_data)
    result = crawler.extract_metrics()

    # ✅ 결과 확인
    print("✅ 오프라인 파싱 성공!")
    print(f"작품명: {result['title']}")
    print(f"총 회차 수: {len(result['episodes'])}")
    print(f"총 조회수(계산): {result['total']['views']['calculated']:,}")
    print(f"총 좋아요(계산): {result['total']['likes']['calculated']:,}")
    print(f"총 댓글(계산): {result['total']['comments']['calculated']:,}")

    # ✅ JSON으로도 저장
    out_path = os.path.join(os.path.dirname(__file__), "outputs", "offline_result.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"💾 결과 저장 완료: {out_path}")


if __name__ == "__main__":
    test_offline_parse()
