import sys, os, json
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from crawler.joara_crawler import JoaraCrawler

# 테스트용 조아라 작품 URL (변경 가능)
TEST_URL = "https://www.joara.com/book/1843062"  # 실제 작품 페이지

def main():
    print("[INFO] JoaraCrawler 실시간 테스트 시작")

    # 크롤러 실행 (HTML 저장 포함)
    crawler = JoaraCrawler(TEST_URL, save_html=True)
    try:
        data = crawler.run()
    except Exception as e:
        print(f"[ERROR] 크롤링 중 오류 발생: {e}")
        return

    # 기본 정보 출력
    print("\n[INFO] 기본 정보")
    print(f"  작품명: {data['title']}")
    print(f"  플랫폼: {data['platform']}")
    print(f"  총 조회수: {data['total']['views']['provided']:,} (계산: {data['total']['views']['calculated']:,})")
    print(f"  총 좋아요: {data['total']['likes']['provided']:,} (계산: {data['total']['likes']['calculated']:,})")
    print(f"  관심 작품 수: {data['total']['interest']:,}")
    print(f"  댓글 수: {data['total']['comments']['provided']:,} (계산: {data['total']['comments']['calculated']:,})")
    print(f"  회차 수: {len(data['episodes'])}")
    print(f"  수집 시각: {data['timestamp']}")

    # 회차별 일부 미리보기
    print("\n[INFO] 회차 미리보기 (상위 3개)")
    for ep in data['episodes'][:3]:
        print(f"  - {ep['title']} ({ep['date']}) | 조회수 {ep['views']} | 좋아요 {ep['likes']} | 댓글 {ep['comments']}")

    # JSON 파일 저장
    output_dir = os.path.join("test", "outputs")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "joara_live_result.json")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"\n[INFO] 결과 저장 완료: {output_path}")

    # 최신 HTML 스냅샷 확인
    snapshot_dir = os.path.join("outputs", "html_snapshots")
    if os.path.exists(snapshot_dir) and os.listdir(snapshot_dir):
        latest_snapshot = sorted(os.listdir(snapshot_dir))[-1]
        print(f"[INFO] 저장된 HTML 스냅샷: {latest_snapshot}")
    else:
        print("[WARN] HTML 스냅샷 폴더가 비어있거나 존재하지 않습니다.")

    print("\n[INFO] JoaraCrawler 테스트 완료")


if __name__ == "__main__":
    main()
