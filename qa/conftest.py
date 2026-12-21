"""
conftest.py
Playwright 브라우저 fixture를 정의한다.
pytest가 test_pages.py 실행 전에 자동으로 로드한다.
"""

import pytest
from playwright.sync_api import sync_playwright

# 검사할 언어 × 기기 조합
TARGETS = [
    {"lang": "ko", "width": 360,  "device": "mobile"},
    {"lang": "ko", "width": 1280, "device": "desktop"},
    {"lang": "en", "width": 360,  "device": "mobile"},
    {"lang": "en", "width": 1280, "device": "desktop"},
    {"lang": "de", "width": 360,  "device": "mobile"},
    {"lang": "de", "width": 1280, "device": "desktop"},
    {"lang": "ar", "width": 360,  "device": "mobile"},
    {"lang": "ar", "width": 1280, "device": "desktop"},
]


@pytest.fixture(scope="session")
def browser():
    """세션 전체에서 브라우저 하나를 공유한다."""
    with sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()


@pytest.fixture(params=TARGETS, ids=lambda t: f"{t['lang']}-{t['device']}")
def page_ctx(browser, request):
    """각 조합마다 새 페이지를 만들고 해당 HTML 파일을 연다."""
    target = request.param
    context = browser.new_context(viewport={"width": target["width"], "height": 800})
    page = context.new_page()

    # 로컬 파일 경로로 열기
    from pathlib import Path
    html_path = Path(__file__).parent.parent / "dist" / target["lang"] / "index.html"
    page.goto(f"file://{html_path}")

    yield page, target

    context.close()
