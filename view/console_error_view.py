# view/console_error_view.py

def show_error(message):
    """에러 메시지 출력"""
    print(f"[ERROR] {message}")


def show_warning(message):
    """경고 메시지 출력"""
    print(f"[WARN] {message}")


def show_info(message):
    """일반 정보 메시지 출력"""
    print(f"[INFO] {message}")
