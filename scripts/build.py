"""
build.py
1. sass 컴파일   : src/scss/main.scss → dist/css/main.css
2. 에셋 복사     : src/assets/        → dist/assets/
3. HTML 생성     : generate.py 실행   → dist/[lang]/index.html
"""

import subprocess
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent


def compile_sass():
    print("▶ SCSS 컴파일 중...")
    result = subprocess.run(
        ["npx", "sass",
         "src/scss/main.scss",
         "dist/css/main.css",
         "--style=compressed"],
        cwd=BASE_DIR,
    )
    if result.returncode != 0:
        raise SystemExit("SCSS 컴파일 실패")
    print("✓ dist/css/main.css 생성 완료")


def copy_assets():
    print("▶ 에셋 복사 중...")
    src = BASE_DIR / "src" / "assets"
    dst = BASE_DIR / "dist" / "assets"
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
    print("✓ dist/assets/ 복사 완료")


def copy_js():
    print("▶ JS 복사 중...")
    src = BASE_DIR / "src" / "js" / "main.js"
    dst = BASE_DIR / "dist" / "js"
    dst.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst / "main.js")
    print("✓ dist/js/main.js 복사 완료")


def generate_html():
    print("▶ HTML 생성 중...")
    result = subprocess.run(
        ["python3", "scripts/generate.py"],
        cwd=BASE_DIR,
    )
    if result.returncode != 0:
        raise SystemExit("HTML 생성 실패")


if __name__ == "__main__":
    compile_sass()
    copy_assets()
    copy_js()
    generate_html()
    print("\n✅ 빌드 완료")
