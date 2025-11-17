# init_env.py
"""
프로젝트 실행 환경 초기화 스크립트
 - sys.path에 프로젝트 루트 자동 추가
 - 패키지 import 문제 방지
"""

import os
import sys

# 현재 파일(init_env.py)의 상위 디렉토리 = 프로젝트 루트
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

def init_environment():
    """프로젝트 경로를 sys.path에 추가"""
    if PROJECT_ROOT not in sys.path:
        sys.path.insert(0, PROJECT_ROOT)
        print(f"[INIT] 프로젝트 루트 추가됨 → {PROJECT_ROOT}")
    else:
        print("[INIT] 프로젝트 루트 이미 등록됨")

    # 주요 하위 폴더 확인 및 패키지 경고 출력
    required_folders = ["crawler", "excel", "test"]
    for folder in required_folders:
        path = os.path.join(PROJECT_ROOT, folder)
        if not os.path.exists(path):
            print(f"[WARN] '{folder}' 폴더를 찾을 수 없습니다: {path}")
        elif not os.path.exists(os.path.join(path, "__init__.py")):
            print(f"[WARN] '{folder}' 패키지로 인식되지 않음 (__init__.py 필요)")

# 모듈 import 시 자동 실행
init_environment()
