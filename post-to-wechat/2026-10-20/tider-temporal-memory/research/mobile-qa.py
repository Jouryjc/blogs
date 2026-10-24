#!/usr/bin/env python3
"""Run after render-preview.ts; inspect all output screenshots before delivery.

Run: python3 research/mobile-qa.py
The browser checks the unmodified article at 430px. Cover previews display the
original file, including its centered square crop; no image asset is modified.
"""
from datetime import datetime, timezone
from pathlib import Path
import json
import sys

from playwright.sync_api import sync_playwright

ARTICLE_DIR = Path(__file__).resolve().parent.parent
QA_DIR = ARTICLE_DIR / "research"
HTML_PATH = ARTICLE_DIR / "doocs-wechat-rendered.html"
COVER_PATH = ARTICLE_DIR / "imgs" / "article-cover.png"
CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
WIDTH, HEIGHT = 430, 920
EXPECTED_IMAGES = ["teaser1.png", "frame1.png", "lifebench_controller_ablation_delta_heatmap.png"]

for required in [CHROME, HTML_PATH, COVER_PATH]:
    if not required.exists():
        raise SystemExit(f"Required file is unavailable: {required}")

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        executable_path=str(CHROME), headless=True,
        args=["--allow-file-access-from-files"],
    )
    try:
        context = browser.new_context(
            viewport={"width": WIDTH, "height": HEIGHT},
            device_scale_factor=1, is_mobile=True, has_touch=True,
        )
        page = context.new_page()
        page.goto(HTML_PATH.as_uri(), wait_until="load", timeout=30000)
        page.evaluate("""async () => {
            await document.fonts.ready;
            await Promise.all([...document.images].map(img =>
                img.complete ? Promise.resolve() : new Promise(resolve => {
                    img.addEventListener('load', resolve, {once:true});
                    img.addEventListener('error', resolve, {once:true});
                })
            ));
        }""")
        metrics = page.evaluate("""() => {
            const width = window.innerWidth;
            const output = document.querySelector('#output');
            if (!output) throw new Error('Rendered article container is missing');
            const overflowing = [...output.querySelectorAll('*')]
                .filter(el => {
                    const r = el.getBoundingClientRect();
                    return r.width > 0 && (r.right > width + 1 || r.left < -1);
                }).map(el => ({
                    tag: el.tagName, class: el.className,
                    text: (el.textContent || '').trim().slice(0, 100),
                    left: Math.round(el.getBoundingClientRect().left),
                    right: Math.round(el.getBoundingClientRect().right),
                }));
            return {
                viewport_width: width,
                document_scroll_width: document.documentElement.scrollWidth,
                body_scroll_width: document.body.scrollWidth,
                content_width: Math.round(output.getBoundingClientRect().width),
                page_height: document.documentElement.scrollHeight,
                overflowing_elements: overflowing,
                inline_images: [...output.querySelectorAll('img')].map(img => ({
                    src: img.getAttribute('src'), alt: img.alt,
                    loaded: img.complete && img.naturalWidth > 0,
                    natural_width: img.naturalWidth, natural_height: img.naturalHeight,
                    rendered_width: Math.round(img.getBoundingClientRect().width),
                    rendered_height: Math.round(img.getBoundingClientRect().height),
                })),
                unresolved_placeholders: /WECHATIMGPH_/.test(document.body.innerText),
            };
        }""")
        screenshots = []
        for name, full_page in [("mobile-first-screen.png", False), ("mobile-full.png", True)]:
            target = QA_DIR / name
            page.screenshot(path=str(target), full_page=full_page)
            screenshots.append(str(target))
        images = page.locator("#output img")
        for i in range(images.count()):
            image = images.nth(i)
            image.scroll_into_view_if_needed()
            figure = image.locator("xpath=ancestor::figure[1]")
            target = figure if figure.count() else image
            output_path = QA_DIR / f"mobile-image-{i + 1}.png"
            target.screenshot(path=str(output_path))
            screenshots.append(str(output_path))

        # New desktop contexts avoid mobile visual-viewport and retained-scroll
        # repaint artifacts. Each target starts at its final size and never resizes.
        cover_metrics = None
        for name, cover_width, cover_height, fit in [
            ("cover-wide-preview.png", 940, 400, "contain"),
            ("cover-centered-square-preview.png", 400, 400, "cover"),
        ]:
            cover_context = browser.new_context(
                viewport={"width": cover_width, "height": cover_height},
                device_scale_factor=1, is_mobile=False, has_touch=False,
            )
            try:
                cover_page = cover_context.new_page()
                # Retain a file origin for the unmodified original cover asset.
                cover_page.goto(COVER_PATH.as_uri(), wait_until="load", timeout=30000)
                cover_page.evaluate("""({src, fit}) => {
                    document.head.innerHTML = '<meta name="viewport" content="width=device-width,initial-scale=1"><style>html,body{margin:0;padding:0;width:100%;height:100%;overflow:hidden;background:#fff}#cover{display:block;width:100vw;height:100vh;object-position:center center}</style>';
                    document.body.innerHTML = '<img id="cover" alt="Original cover">';
                    const img = document.querySelector('#cover');
                    img.style.objectFit = fit;
                    img.src = src;
                    window.scrollTo(0, 0);
                }""", {"src": COVER_PATH.as_uri(), "fit": fit})
                cover_page.wait_for_function("document.querySelector('#cover').complete && document.querySelector('#cover').naturalWidth > 0", timeout=30000)
                cover_page.evaluate("""async () => {
                    await document.querySelector('#cover').decode();
                    await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
                }""")
                cover_metrics = cover_page.evaluate("""() => {
                    const img = document.querySelector('#cover');
                    return {width: img.naturalWidth, height: img.naturalHeight, ratio: img.naturalWidth / img.naturalHeight};
                }""")
                cover_output = QA_DIR / name
                cover_page.screenshot(path=str(cover_output), full_page=False)
                screenshots.append(str(cover_output))
            finally:
                cover_context.close()

        inline = metrics["inline_images"]
        checks = {
            "viewport_430px": metrics["viewport_width"] == WIDTH,
            "no_document_overflow": metrics["document_scroll_width"] <= WIDTH,
            "no_body_overflow": metrics["body_scroll_width"] <= WIDTH,
            "no_overflowing_content_elements": not metrics["overflowing_elements"],
            "three_inline_images": len(inline) == len(EXPECTED_IMAGES),
            "expected_original_paper_figures": [Path(image["src"]).name for image in inline] == EXPECTED_IMAGES,
            "all_inline_images_loaded": len(inline) == len(EXPECTED_IMAGES) and all(image["loaded"] for image in inline),
            "no_placeholders": not metrics["unresolved_placeholders"],
            "cover_ratio_2_35": abs(cover_metrics["ratio"] - 2.35) <= 0.025,
            "cover_resolution_sufficient": cover_metrics["width"] >= 940 and cover_metrics["height"] >= 400,
        }
        result = {
            "verified_at": datetime.now(timezone.utc).isoformat(),
            "success": all(checks.values()),
            "browser": "Google Chrome headless through Playwright",
            "html": str(HTML_PATH), "viewport": {"width": WIDTH, "height": HEIGHT},
            "checks": checks, "metrics": metrics, "cover_metrics": cover_metrics,
            "screenshots": screenshots,
            "visual_review": "Inspect article screenshots, original paper figure labels and centered square cover crop before delivery.",
        }
        (QA_DIR / "mobile-qa.json").write_text(json.dumps(result, ensure_ascii=False, indent=2))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if not result["success"]:
            sys.exit(1)
    finally:
        browser.close()
