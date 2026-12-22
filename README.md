# NOVAE — 글로벌 제품 런칭 페이지

가상 브랜드 **NOVAE**의 무선 이어폰 **NOVAE Buds One** 글로벌 런칭 페이지 포트폴리오.  
PTKOREA 퍼블리싱 인턴 지원용 프로젝트로, 채용공고 업무를 1:1로 구현했다.

| 채용공고 업무 | 구현 내용 |
|---|---|
| 글로벌 웹페이지 제작·확산 | 마스터 템플릿 1장 → ko / en / de / ar 4개 언어 페이지 자동 생성 |
| 웹페이지 QA | Python + Playwright 언어·기기별 자동 검수 |
| 업무 자동화 툴 | 번역 Excel → HTML 자동 생성, QA 결과 → Excel 리포트 |

---

## 기술 스택

- **HTML / SCSS / JS** — 순수 시맨틱 마크업, BEM, 모바일 우선 반응형
- **Python 3** — Jinja2, openpyxl, Playwright, axe-playwright-python
- **빌드** — npm sass

---

## 주요 기능

### 다국어 페이지 자동 생성
`data/translations.xlsx` 번역 시트를 읽어 4개 언어 HTML을 자동 생성한다.  
새 언어는 Excel에 열 하나만 추가하면 확산 가능한 구조다.

### 모바일 햄버거 메뉴
768px 미만에서 언어 전환 버튼이 햄버거 메뉴로 전환된다.  
클릭 토글, Escape 키, 바깥 클릭 닫기, `aria-expanded` 접근성 처리를 포함한다.

### RTL 레이아웃 대응
아랍어 페이지는 `dir="rtl"` + CSS 논리 속성(`inset-inline-end` 등)으로  
별도 CSS 없이 LTR/RTL이 자동 반전된다.

### QA 자동화
Python + Playwright로 4개 언어 × 2개 기기 32개 항목을 자동 검수한다.  
수동 검수 대비 검수 시간을 **87% 단축** (210초 → 27초).

검사 항목:
1. 스크린샷 저장
2. `<img>` alt 누락 감지
3. 텍스트 넘침 감지 (scrollWidth > clientWidth)
4. WCAG 접근성 위반 (axe)

결과는 PASS/FAIL 색상 표기 Excel 리포트(`qa/qa_report.xlsx`)로 자동 저장된다.

---

## 스크린샷

| | 모바일 (360px) | 데스크톱 (1280px) |
|---|---|---|
| **한국어** | ![ko-mobile](qa/screenshots/ko-mobile.png) | ![ko-desktop](qa/screenshots/ko-desktop.png) |
| **English** | ![en-mobile](qa/screenshots/en-mobile.png) | ![en-desktop](qa/screenshots/en-desktop.png) |
| **Deutsch** | ![de-mobile](qa/screenshots/de-mobile.png) | ![de-desktop](qa/screenshots/de-desktop.png) |
| **العربية** | ![ar-mobile](qa/screenshots/ar-mobile.png) | ![ar-desktop](qa/screenshots/ar-desktop.png) |

---

## 실행 방법

### 환경 설정

```bash
# Python 의존성
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium

# npm 의존성
npm install
```

### 빌드

```bash
python3 scripts/build.py
```

`dist/` 폴더에 4개 언어 HTML, CSS, JS, 에셋이 생성된다.

### QA 실행

```bash
# 테스트 실행
python3 -m pytest qa/test_pages.py -v --json-report --json-report-file=qa/result.json

# Excel 리포트 생성
python3 qa/report.py
```

---

## 폴더 구조

```
NOVAE/
├── src/
│   ├── scss/          # SCSS 소스 (토큰, 컴포넌트, 섹션 partial)
│   ├── js/            # 바닐라 JS
│   └── assets/        # SVG 이미지
├── templates/         # Jinja2 HTML 템플릿
├── data/              # translations.xlsx
├── scripts/           # build.py, generate.py
├── qa/                # Playwright 테스트, 스크린샷, 리포트
└── dist/              # 빌드 산출물
```
