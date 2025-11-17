# excel/excel_writer.py
import os, json
from openpyxl import Workbook, load_workbook
from datetime import datetime

from .sheet_summary import write_summary
from .sheet_current_episodes import write_current_episodes
from .sheet_episode_timeline import write_episode_timeline
from .sheet_total_timeline import write_total_timeline
from .sheet_raw_data import write_raw_data
from .sheet_log import write_log


class ExcelWriter:
    SAVE_DIR = "data"

    def __init__(self, data: dict):
        self.data = data
        os.makedirs(self.SAVE_DIR, exist_ok=True)
        safe_title = "".join(c for c in data["title"] if c.isalnum() or c in (" ", "_", "-"))
        self.filepath = f"{self.SAVE_DIR}/{safe_title}_{data['platform']}.xlsx"

    def _load_prev_data(self, wb):
        """Raw Data 시트에서 직전 JSON 불러오기"""
        try:
            ws = wb["Raw Data"]
            if ws.max_row >= 2:
                raw_json = ws.cell(row=ws.max_row, column=2).value
                return json.loads(raw_json)
        except Exception:
            pass
        return None

    def save(self):
        """모든 시트 작성 및 엑셀 저장"""
        if os.path.exists(self.filepath):
            wb = load_workbook(self.filepath)
            prev_data = self._load_prev_data(wb)
        else:
            wb = Workbook()
            if "Sheet" in wb.sheetnames:
                wb.remove(wb["Sheet"])
            prev_data = None

        write_summary(wb, self.data, prev_data)
        write_current_episodes(wb, self.data, prev_data)
        write_episode_timeline(wb, self.data)
        write_total_timeline(wb, self.data)
        write_raw_data(wb, self.data)
        write_log(wb, f"{datetime.now()} - 수집 완료")

        wb.save(self.filepath)
        print(f"[SAVE] 엑셀 저장 완료 → {self.filepath}")
        return self.filepath
