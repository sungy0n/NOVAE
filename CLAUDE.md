# NOVAE — 글로벌 제품 런칭 페이지 포트폴리오

PTKOREA 퍼블리싱 인턴 지원용 포트폴리오 프로젝트.
가상 브랜드 **NOVAE**의 무선 이어폰 **NOVAE Buds One** 글로벌 런칭 페이지를 제작하고,
Python + Playwright로 QA를 자동화하는 프로젝트다.

---

## 프로젝트 목적 (채용공고 업무 1:1 대응)

| 채용공고 업무              | 이 프로젝트에서 구현한 것                                        |
| -------------------------- | ---------------------------------------------------------------- |
| 글로벌 웹페이지 제작·확산 | 마스터 템플릿 1장 → ko / en / de / ar 4개 언어 페이지 자동 생성 |
| 웹페이지 QA                | Python + Playwright 언어·기기별 자동 검수                       |
| 업무 자동화 툴             | 번역 Excel → HTML 자동 생성, QA 결과 → Excel 리포트            |

---

## 기술 스택

### 프론트엔드

- **HTML**: 순수 시맨틱 마크업 (React·Tailwind 미사용, 퍼블리싱 기본기 시연 목적)
- **CSS**: SCSS (npm `sass`로 컴파일) — partial 분리, 디자인 토큰 중앙화
- **JS**: 바닐라 JavaScript — 언어 전환 인터랙션

### 백엔드 자동화 (Python 3)

- `openpyxl`: 번역 Excel 읽기 / QA 리포트 Excel 쓰기
- `Jinja2`: HTML 템플릿 렌더링
- `Playwright` (sync API): 브라우저 자동화 QA
- `axe-playwright-python`: 접근성 자동 검수

### 배포

- **GitHub** — `dist/` 폴더 빌드 산출물 포함 저장소 공개

---

## 폴더 구조

```
NOVAE/
├── CLAUDE.md
├── .gitignore
├── package.json                   # npm: sass
├── requirements.txt               # Python 의존성
│
├── src/
│   ├── scss/
│   │   ├── _tokens.scss           # 디자인 토큰 (색상·간격·폰트·radius)
│   │   ├── _reset.scss
│   │   ├── _base.scss
│   │   ├── components/
│   │   │   ├── _button.scss
│   │   │   ├── _feature-card.scss
│   │   │   ├── _spec-table.scss
│   │   │   └── _lang-switcher.scss
│   │   ├── sections/
│   │   │   ├── _header.scss        # 언어 선택 nav 포함 (섹션 아님, 구조 요소)
│   │   │   ├── _hero.scss
│   │   │   ├── _features.scss
│   │   │   ├── _specs.scss
│   │   │   └── _footer.scss
│   │   └── main.scss
│   ├── js/
│   │   └── main.js
│   └── assets/
│       └── images/                # SVG 로고·제품 이미지
│
├── templates/
│   ├── base.html                  # HTML 뼈대 (lang, dir 변수)
│   └── page.html                  # 전체 섹션 포함 메인 템플릿
│
├── data/
│   └── translations.xlsx          # 열: key | ko | en | de | ar
│
├── scripts/
│   ├── generate.py                # Excel → dist/[lang]/index.html
│   └── build.py                   # sass 컴파일 + 에셋 복사 + generate 실행
│
├── qa/
│   ├── conftest.py                # Playwright fixture
│   ├── test_pages.py              # 언어·기기별 검수 테스트
│   └── report.py                  # 결과 → qa_report.xlsx
│
└── dist/                          # 빌드 산출물
    ├── ko/index.html
    ├── en/index.html
    ├── de/index.html
    ├── ar/index.html
    ├── css/main.css
    ├── js/main.js
    └── assets/images/
```

---

## 단계별 작업 계획

### 단계 1 — 프로젝트 초기 설정

결과물: `package.json`, `requirements.txt`, `.gitignore`, Python venv
핵심: sass 컴파일 npm 스크립트, Python 의존성 고정, dist/ git 무시 여부 결정

### 단계 2 — SCSS 토큰 & 컴포넌트

결과물: `_tokens.scss` + 4개 컴포넌트 partial + 5개 섹션 partial + `main.scss`
핵심: CSS custom property가 아닌 SCSS 변수로 토큰 관리, 모바일 우선 반응형(360/768/1280), RTL용 논리 속성

### 단계 3 — Jinja2 HTML 마스터 템플릿

결과물: `base.html`, `page.html`
핵심: `{{ lang }}` / `{{ dir }}` 동적 주입, 시맨틱 태그, 올바른 heading 순서, 접근성 속성
페이지 구성: Header(lang switcher) + Hero + 기능 카드 + 스펙 표 + Footer

### 단계 4 — 번역 데이터 Excel

결과물: `data/translations.xlsx`
핵심: key 열 + 4개 언어 열, Hero·기능·스펙·Footer 전 문구 포함

### 단계 5 — 페이지 생성 스크립트

결과물: `scripts/generate.py`, `scripts/build.py`
핵심: openpyxl로 Excel 읽기 → dict 구성 → Jinja2 렌더 → dist/[lang]/ 출력, sass CLI 호출

### 단계 6 — JavaScript 인터랙션

결과물: `src/js/main.js`
핵심: 언어 전환(현재 경로 기반 URL 이동), 키보드 접근성

### 단계 7 — QA 자동화

결과물: `qa/conftest.py`, `qa/test_pages.py`, `qa/report.py`
핵심: 모바일(360px)·데스크톱(1280px) 뷰포트, 4가지 항목 검사, 결과를 Excel로 저장

QA 검사 항목 (4개):

1. **스크린샷** — 언어×기기 조합마다 스크린샷 저장
2. **alt 누락** — `<img>` 태그에 alt 속성 없는 것 감지
3. **텍스트 넘침** — 요소의 scrollWidth > clientWidth 여부 확인
4. **axe** — axe-playwright-python으로 WCAG 위반 자동 감지


### 단계 8 — 최종 점검 & 문서화

결과물: README.md
핵심: 실행 방법 정리, QA 결과 스크린샷 포함

---

## 퍼블리싱 품질 기준

- **시맨틱**: `header > nav`, `main > section`, `footer`, heading 순서 h1→h2→h3
- **반응형**: 모바일 우선 — 360px 기준 작성 후 768 / 1280 미디어 쿼리로 확장
- **접근성**: 이미지 `alt`, 키보드 포커스 아웃라인, 명도 대비 4.5:1 이상, `lang` 속성
- **다국어**: 독일어 긴 텍스트에서 버튼·카드 깨짐 방지 (overflow-wrap, min-width 없애기), 아랍어 `dir="rtl"` + `margin-inline` 등 논리 속성 사용
- **SCSS**: 모든 토큰을 `_tokens.scss` 한 곳에 모으고, 컴포넌트별 partial 분리

