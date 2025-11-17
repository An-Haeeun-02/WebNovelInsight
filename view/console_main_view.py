# view/console_main_view.py
import os

def clear_screen():
    """콘솔 화면 초기화 (Windows / macOS / Linux 지원)"""
    os.system('cls' if os.name == 'nt' else 'clear')


def show_start_screen():
    """프로그램 시작 화면"""
    clear_screen()
    print("=========================================")
    print(" 웹소설 지표 분석기 (NovelMetrics Analyzer)")
    print("=========================================")
    print("데이터 기반으로 내 작품의 성장 흐름을 분석합니다.")
    print("-----------------------------------------")
    print("1. 등록된 작품 분석하기")
    print("2. 새로운 작품 등록하기")
    print("3. 프로그램 종료")
    print("-----------------------------------------")
    return input("선택 (1~3): ")


def show_registered_list(items):
    """등록된 작품 목록 출력"""
    print("-----------------------------------------")
    print(" 등록된 작품 목록")
    print("-----------------------------------------")
    if not items:
        print("등록된 작품이 없습니다.")
    else:
        for i, item in enumerate(items, 1):
            print(f"[{i}] {item['title']} ({item['platform']}) - 마지막 분석: {item['last_analysis']}")
    print("-----------------------------------------")
    return input("분석할 작품 번호 또는 이름 입력 (Q: 종료): ")


def show_register_prompt():
    """신규 작품 등록 입력"""
    print("-----------------------------------------")
    print(" 신규 작품 등록")
    print("-----------------------------------------")
    title = input("작품 이름을 입력하세요: ")
    url = input("작품 URL을 입력하세요: ")
    print("플랫폼 자동 인식 중...")
    return title, url
