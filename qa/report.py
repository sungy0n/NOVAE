"""
report.py
pytest 결과 JSON을 읽어서 qa_report.xlsx로 저장한다.

실행 순서:
    1. python3 -m pytest qa/test_pages.py -v --json-report --json-report-file=qa/result.json
    2. python3 qa/report.py
"""

import json
import openpyxl
from openpyxl.styles import PatternFill, Font
from pathlib import Path

RESULT_FILE = Path(__file__).parent / "result.json"
REPORT_FILE = Path(__file__).parent / "qa_report.xlsx"

# 셀 색상
GREEN = PatternFill("solid", fgColor="C6EFCE")
RED   = PatternFill("solid", fgColor="FFC7CE")


def make_report():
    with open(RESULT_FILE, encoding="utf-8") as f:
        data = json.load(f)

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "QA 결과"

    # 헤더
    headers = ["테스트 이름", "언어-기기", "결과", "오류 메시지"]
    ws.append(headers)
    for cell in ws[1]:
        cell.font = Font(bold=True)

    # 결과 행 추가
    for test in data.get("tests", []):
        name     = test.get("nodeid", "")
        outcome  = test.get("outcome", "")
        message  = ""

        if outcome == "failed":
            message = test.get("call", {}).get("longrepr", "")[:300]

        # nodeid에서 언어-기기 파싱 (예: test_alt[ko-mobile])
        lang_device = ""
        if "[" in name and "]" in name:
            lang_device = name[name.index("[") + 1 : name.index("]")]

        test_name = name.split("::")[1] if "::" in name else name

        row = [test_name, lang_device, "PASS" if outcome == "passed" else "FAIL", message]
        ws.append(row)

        # 결과 셀 색상
        result_cell = ws.cell(row=ws.max_row, column=3)
        result_cell.fill = GREEN if outcome == "passed" else RED

    # 열 너비
    ws.column_dimensions["A"].width = 25
    ws.column_dimensions["B"].width = 15
    ws.column_dimensions["C"].width = 10
    ws.column_dimensions["D"].width = 60

    wb.save(REPORT_FILE)
    print(f"리포트 저장 완료: {REPORT_FILE}")


if __name__ == "__main__":
    make_report()
