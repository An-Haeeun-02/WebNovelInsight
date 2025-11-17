# view/console_analysis_view.py

def show_analysis_progress(stage, total):
    """분석 진행 단계를 표시"""
    print(f"[진행] [{stage}/{total}] 단계 실행 중...")


def show_analysis_complete():
    """분석 완료 메시지"""
    print("-----------------------------------------")
    print(" 분석 완료!")
    print("-----------------------------------------")


def show_analysis_summary(data):
    """분석 결과 요약 출력"""
    print("=========================================")
    print(f" {data['title']} ({data['platform']})")
    if 'author' in data and data['author']:
        print(f" 작가: {data['author']}")
    print("=========================================")
    print(f"분석 시각: {data['timestamp']}")
    print("-----------------------------------------")
    print("지표 총계")
    print(f"  조회수   : {data['total']['views']['provided']:,} (계산: {data['total']['views']['calculated']:,})")
    print(f"  좋아요   : {data['total']['likes']['provided']:,} (계산: {data['total']['likes']['calculated']:,})")
    print(f"  관작     : {data['total']['interest']:,}")
    print(f"  댓글     : {data['total']['comments']['provided']:,} (계산: {data['total']['comments']['calculated']:,})")
    print("-----------------------------------------")
    print(f"회차 수: {len(data['episodes'])}")
    print(f"결과 파일: ./test/outputs/joara_live_result.json")
    print("-----------------------------------------")


def show_analysis_preview(data, limit=3):
    """회차별 일부 미리보기"""
    print("\n[INFO] 회차 미리보기 (상위 3개)")
    for ep in data['episodes'][:limit]:
        print(f"  - {ep['title']} ({ep['date']}) | 조회수 {ep['views']} | 좋아요 {ep['likes']} | 댓글 {ep['comments']}")
