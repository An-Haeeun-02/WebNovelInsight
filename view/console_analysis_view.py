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
    """분석 결과 요약 출력 (플랫폼별로 존재하는 항목만 출력)"""
    print("=========================================")
    print(f" {data['title']} ({data['platform']})")
    if 'author' in data and data['author']:
        print(f" 작가: {data['author']}")
    print("=========================================")
    print(f"분석 시각: {data['timestamp']}")
    print("-----------------------------------------")
    print("지표 총계")

    total = data.get("total", {})

    # 조회수
    if "views" in total:
        provided = total["views"].get("provided")
        calculated = total["views"].get("calculated")
        if provided is not None:
            print(f"  조회수   : {provided:,} (계산: {calculated:,})")
        else:
            print(f"  조회수   : {calculated:,}")

    # 좋아요 (hearts 또는 likes 모두 지원)
    if "likes" in total or "hearts" in total:
        value = None
        if "likes" in total and isinstance(total["likes"], dict):
            provided = total["likes"].get("provided")
            calculated = total["likes"].get("calculated")
            if provided is not None:
                print(f"  좋아요   : {provided:,} (계산: {calculated:,})")
            else:
                print(f"  좋아요   : {calculated:,}")
        else:
            value = total.get("hearts")
            if value not in [None, 0]:
                print(f"  좋아요   : {value:,}")


    # 관작 (관심)
    if "interest" in total and total["interest"] not in [None, 0]:
        print(f"  관작     : {total['interest']:,}")

    # 리뷰
    if "reviews" in total and total["reviews"] not in [None, 0]:
        print(f"  리뷰     : {total['reviews']:,}")

    # 댓글
    if "comments" in total:
        provided = total["comments"].get("provided")
        calculated = total["comments"].get("calculated")
        if provided is not None:
            print(f"  댓글     : {provided:,} (계산: {calculated:,})")
        else:
            print(f"  댓글     : {calculated:,}")

    # 별점
    if "rating" in total and total["rating"] not in [None, 0]:
        print(f"  별점     : {total['rating']:.2f}")

    print("-----------------------------------------")
    print(f"회차 수: {len(data.get('episodes', []))}")
    print(f"결과 파일: ./test/outputs/{data['platform']}_result.json")
    print("-----------------------------------------")


def show_analysis_preview(data, limit=3):
    """회차별 일부 미리보기"""
    print("\n[INFO] 회차 미리보기 (상위 3개)")
    for ep in data.get('episodes', [])[:limit]:
        title = ep.get('title', 'Untitled')
        date = ep.get('date', '')
        views = ep.get('views', 0)
        likes = ep.get('likes', None)
        comments = ep.get('comments', None)
        rating = ep.get('rating', None)

        parts = [f"조회수 {views}"]
        if likes is not None:
            parts.append(f"좋아요 {likes}")
        if comments is not None:
            parts.append(f"댓글 {comments}")
        if rating is not None and rating != 0:
            parts.append(f"별점 {rating}")

        info = " | ".join(parts)
        print(f"  - {title} ({date}) | {info}")
