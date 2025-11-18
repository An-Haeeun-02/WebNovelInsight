# main.py
import os, sys, time, json
from datetime import datetime, timedelta

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from view.console_main_view import (
    show_start_screen,
    show_registered_list,
    show_register_prompt,
    clear_screen
)
from view.console_analysis_view import (
    show_analysis_progress,
    show_analysis_complete,
    show_analysis_summary,
    show_analysis_preview,
)
from view.console_error_view import show_info, show_error, show_warning
from crawler.joara_crawler import JoaraCrawler
from crawler.naver_crawler import NaverWebnovelCrawler
from excel.excel_writer import ExcelWriter

DATA_FILE = "data/registered_works.json"


# ──────────────────────────────
# 등록 작품 관리
# ──────────────────────────────
def load_registered():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_registered(items):
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)


def find_platform(url):
    if "joara.com" in url:
        return "조아라"
    elif "novel.naver.com" in url:
        return "네이버"
    return "기타"


# ──────────────────────────────
# 분석 루틴
# ──────────────────────────────
def analyze_work(title, platform, url):
    show_info(f"{platform} 작품 분석 시작: {title}")
    total_stages = 4

    crawler = JoaraCrawler(url) if platform == "조아라" else NaverWebnovelCrawler(url)

    show_analysis_progress(1, total_stages)
    html_data = crawler.fetch()

    show_analysis_progress(2, total_stages)
    crawler.parse(html_data)
    data = crawler.extract_metrics()

    show_analysis_progress(3, total_stages)
    show_analysis_summary(data)
    show_analysis_preview(data)

    show_analysis_progress(4, total_stages)
    writer = ExcelWriter(data)
    saved_path = writer.save()

    show_analysis_complete()
    show_info(f"엑셀 파일 저장 완료: {saved_path}")

    # 분석 시각 갱신
    works = load_registered()
    for w in works:
        if w["title"] == title:
            w["last_analysis"] = datetime.now().strftime("%Y-%m-%d %H:%M")
            break
    save_registered(works)


# ──────────────────────────────
# 시간 제한 검사 (1시간)
# ──────────────────────────────
def can_analyze(work):
    """1시간 이내 재분석 제한"""
    last_time = work.get("last_analysis")
    if last_time == "미분석":
        return True

    try:
        last_dt = datetime.strptime(last_time, "%Y-%m-%d %H:%M")
    except:
        return True

    now = datetime.now()
    diff = now - last_dt
    if diff < timedelta(hours=1):
        remaining = timedelta(hours=1) - diff
        mins = int(remaining.total_seconds() // 60)
        show_warning(f"마지막 분석 후 1시간 미만 경과 ({mins}분 남음).")
        return False
    return True


# ──────────────────────────────
# 메인 루프
# ──────────────────────────────
def main():
    while True:
        choice = show_start_screen()

        # [1] 등록된 작품 목록
        if choice == "1":
            works = load_registered()
            if not works:
                show_warning("등록된 작품이 없습니다. 먼저 등록하세요.")
                time.sleep(1.5)
                continue

            sel = show_registered_list(works)
            if sel.lower() == "q":
                continue

            try:
                idx = int(sel) - 1
                work = works[idx]
            except:
                show_error("잘못된 입력입니다.")
                continue

            # 🔹 1시간 제한 검사
            if not can_analyze(work):
                time.sleep(2)
                continue

            analyze_work(work["title"], work["platform"], work["url"])
            input("엔터를 눌러 메뉴로 돌아갑니다...")

        # [2] 신규 등록
        elif choice == "2":
            title, url = show_register_prompt()
            platform = find_platform(url)

            if platform == "기타":
                show_error("지원하지 않는 플랫폼입니다.")
                time.sleep(1.5)
                continue

            confirm = input("분석을 시작하시겠습니까? [Y/N]: ").strip().lower()
            works = load_registered()
            works.append({
                "title": title,
                "platform": platform,
                "url": url,
                "last_analysis": "미분석"
            })
            save_registered(works)
            show_info(f"{platform} 작품 '{title}' 등록 완료!")

            if confirm == "y":
                analyze_work(title, platform, url)

            time.sleep(1.5)

        # [3] 종료
        elif choice == "3":
            clear_screen()
            print("프로그램을 종료합니다. 이용해 주셔서 감사합니다.")
            break

        else:
            show_warning("1~3 중에서 선택해주세요.")
            time.sleep(1.2)


if __name__ == "__main__":
    main()
