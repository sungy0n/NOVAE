"""
generate.py
translations.xlsx를 읽어서 언어별 index.html을 dist/[lang]/에 생성한다.
"""

import openpyxl
from jinja2 import Environment, FileSystemLoader
from pathlib import Path

# ── 1. 경로 설정 ──────────────────────────────────────────────────
BASE_DIR   = Path(__file__).parent.parent   # 프로젝트 루트
DATA_FILE  = BASE_DIR / "data" / "translations.xlsx"
TMPL_DIR   = BASE_DIR / "templates"
DIST_DIR   = BASE_DIR / "dist"

# ── 2. 언어 설정 ──────────────────────────────────────────────────
LOCALES = [
    {"code": "ko", "dir": "ltr", "label": "한국어"},
    {"code": "en", "dir": "ltr", "label": "English"},
    {"code": "de", "dir": "ltr", "label": "Deutsch"},
    {"code": "ar", "dir": "rtl", "label": "العربية"},
]


def load_translations(filepath):
    """Excel에서 번역 데이터를 읽어 { lang: { key: value } } 형태로 반환한다."""
    wb = openpyxl.load_workbook(filepath)
    ws = wb.active

    # 1행에서 언어 코드 읽기: ['key', 'ko', 'en', 'de', 'ar']
    headers = [cell.value for cell in ws[1]]
    langs   = headers[1:]   # key 열 제외

    # 언어별 딕셔너리 초기화
    data = {lang: {} for lang in langs}

    # 2행부터 데이터 읽기
    for row in ws.iter_rows(min_row=2, values_only=True):
        key = row[0]
        if not key:
            continue
        for i, lang in enumerate(langs):
            data[lang][key] = row[i + 1] or ""

    return data


def render_pages(translations):
    """언어별로 Jinja2 템플릿을 렌더링하고 dist/[lang]/index.html에 저장한다."""
    env = Environment(loader=FileSystemLoader(str(TMPL_DIR)))
    template = env.get_template("page.html")

    for locale in LOCALES:
        lang = locale["code"]
        t    = translations.get(lang, {})

        # 언어 전환 링크 목록 (현재 언어 제외하고 모두 연결)
        locales_ctx = [
            {
                "code":  loc["code"],
                "label": loc["label"],
                "href":  f"../{loc['code']}/index.html",
            }
            for loc in LOCALES
        ]

        # 템플릿에 전달할 컨텍스트
        context = {
            "lang":     lang,
            "dir":      locale["dir"],
            "css_path": "../css/main.css",
            "js_path":  "../js/main.js",
            "img_path": "../assets/images/",
            "locales":  locales_ctx,
            "t":        t,
        }

        # 렌더링
        html = template.render(**context)

        # dist/[lang]/ 폴더 생성 후 저장
        out_dir = DIST_DIR / lang
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(html, encoding="utf-8")

        print(f"생성 완료: dist/{lang}/index.html")


if __name__ == "__main__":
    translations = load_translations(DATA_FILE)
    render_pages(translations)
    print("모든 언어 페이지 생성 완료")
