"""
test_pages.py
4가지 QA 항목을 언어×기기 조합마다 검사한다.

실행 방법:
    python3 -m pytest qa/test_pages.py -v
"""

from pathlib import Path
from axe_playwright_python.sync_playwright import Axe

SCREENSHOT_DIR = Path(__file__).parent / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)


def check_screenshot(page, lang, device):
    """언어·기기 조합마다 스크린샷을 저장한다."""
    path = SCREENSHOT_DIR / f"{lang}-{device}.png"
    page.screenshot(path=str(path), full_page=True)


def check_alt(page):
    """alt 속성이 없는 img 태그를 반환한다."""
    missing = page.eval_on_selector_all(
        "img",
        "els => els.filter(el => !el.hasAttribute('alt')).map(el => el.outerHTML)"
    )
    return missing


def check_overflow(page):
    """scrollWidth > clientWidth 인 요소(텍스트 넘침)를 반환한다.
    sr-only, overflow:auto/hidden 요소는 제외한다."""
    overflowing = page.evaluate("""
        () => {
            const all = document.querySelectorAll('*');
            const result = [];
            all.forEach(el => {
                const style = window.getComputedStyle(el);
                const overflowX = style.overflowX;
                // sr-only 또는 overflow 처리된 요소는 건너뜀
                if (el.classList.contains('sr-only')) return;
                if (overflowX === 'auto' || overflowX === 'hidden' || overflowX === 'scroll') return;
                if (el.scrollWidth > el.clientWidth + 2) {
                    result.push(el.className + ' | scrollWidth:' + el.scrollWidth + ' clientWidth:' + el.clientWidth);
                }
            });
            return result;
        }
    """)
    return overflowing


def check_axe(page):
    """axe로 WCAG 접근성 위반 항목을 반환한다."""
    axe = Axe()
    results = axe.run(page)
    violations = results.response.get("violations", [])
    return violations


# ── pytest 테스트 함수 ───────────────────────────────────────────────

def test_screenshot(page_ctx):
    """스크린샷 저장 — 항상 통과, 결과물 확인용"""
    page, target = page_ctx
    check_screenshot(page, target["lang"], target["device"])


def test_alt(page_ctx):
    """alt 누락 img가 없어야 한다."""
    page, target = page_ctx
    missing = check_alt(page)
    assert missing == [], f"[{target['lang']}-{target['device']}] alt 누락: {missing}"


def test_overflow(page_ctx):
    """텍스트 넘침 요소가 없어야 한다."""
    page, target = page_ctx
    overflowing = check_overflow(page)
    assert overflowing == [], f"[{target['lang']}-{target['device']}] 텍스트 넘침: {overflowing}"


def test_axe(page_ctx):
    """axe 접근성 위반이 없어야 한다."""
    page, target = page_ctx
    violations = check_axe(page)
    messages = [f"{v['id']}: {v['description']}" for v in violations]
    assert violations == [], f"[{target['lang']}-{target['device']}] axe 위반:\n" + "\n".join(messages)
