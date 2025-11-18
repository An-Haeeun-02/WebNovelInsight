# excel/excel_writer.py
import os, re
from datetime import datetime
from openpyxl import Workbook, load_workbook

from .sheet_summary import write_summary
from .sheet_current_episodes import write_current_episodes
from .sheet_episode_timeline import write_episode_timeline
from .sheet_total_timeline import write_total_timeline
from .sheet_raw_data import write_raw_data
from .sheet_log import write_log


class ExcelWriter:
    def __init__(self, data):
        os.makedirs("data", exist_ok=True)
        self.data = data

        # ✅ 파일명 안전화
        raw_title = data["title"]
        safe_title = re.sub(r'[\\/*?:"<>|]', "", raw_title).strip()[:50]
        platform = data["platform"]
        self.filepath = os.path.join("data", f"{safe_title}_{platform}.xlsx")

    def save(self):
        # ✅ 1️⃣ 기존 파일이 있으면 불러오기, 없으면 새 Workbook
        if os.path.exists(self.filepath):
            print(f"[INFO] 기존 엑셀 파일 로드: {self.filepath}")
            wb = load_workbook(self.filepath)
        else:
            print(f"[INFO] 새 엑셀 파일 생성: {self.filepath}")
            wb = Workbook()
            if "Sheet" in wb.sheetnames:
                wb.remove(wb["Sheet"])

        # ✅ 2️⃣ 시트 갱신
        write_summary(wb, self.data)                # 항상 갱신
        write_current_episodes(wb, self.data)       # 항상 갱신
        write_episode_timeline(wb, self.data)       # 누적
        write_total_timeline(wb, self.data)         # 누적
        write_raw_data(wb, self.data)               # 누적
        write_log(wb, self.data)                    # 누적

        # ✅ 3️⃣ 안전 저장
        try:
            wb.save(self.filepath)
        except (PermissionError, OSError):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            alt_path = self.filepath.replace(".xlsx", f"_{timestamp}.xlsx")
            wb.save(alt_path)
            print(f"[WARN] 파일 잠금 상태 → 새 파일로 저장됨: {alt_path}")
            self.filepath = alt_path

        return self.filepath
