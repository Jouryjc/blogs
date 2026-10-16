#!/usr/bin/env python3
"""Render the local article in real Chrome and record 430px mobile evidence.

Run after render-preview.ts: python3 research/mobile-qa.py
The checks do not hide overflow or change typography/content to force a pass.
"""
from datetime import datetime, timezone
from pathlib import Path
import json
import sys

from playwright.sync_api import sync_playwright

ARTICLE_DIR = Path(__file__).resolve().parent.parent
QA_DIR = ARTICLE_DIR / "research"
HTML_PATH = ARTICLE_DIR / "doocs-wechat-rendered.html"
CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
WIDTH, HEIGHT = 430, 920

if not CHROME.exists():
    raise SystemExit("Google Chrome executable is unavailable")
if not HTML_PATH.exists():
    raise SystemExit("Run render-preview.ts before mobile QA")

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        executable_path=str(CHROME),
        headless=True,
        args=["--allow-file-access-from-files"],
    )
    try:
        context = browser.new_context(
            viewport={"width": WIDTH, "height": HEIGHT},
            device_scale_factor=1,
            is_mobile=True,
            has_touch=True,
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
            const images = [...document.querySelectorAll('#output img')];
            const overflowing = [...document.querySelectorAll('#output *')]
                .filter(el => {
                    const rect = el.getBoundingClientRect();
                    return rect.width > 0 && (rect.right > width + 1 || rect.left < -1);
                })
                .map(el => ({
                    tag: el.tagName, class: el.className,
                    text: (el.textContent || '').trim().slice(0, 100),
                    left: Math.round(el.getBoundingClientRect().left),
                    right: Math.round(el.getBoundingClientRect().right),
                }));
            return {
                viewport_width: width,
                document_scroll_width: document.documentElement.scrollWidth,
                body_scroll_width: document.body.scrollWidth,
                content_width: Math.round(document.querySelector('#output').getBoundingClientRect().width),
                page_height: document.documentElement.scrollHeight,
                overflowing_elements: overflowing,
                inline_images: images.map(img => ({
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
        first_screen = QA_DIR / "mobile-first-screen.png"
        page.screenshot(path=str(first_screen), full_page=False)
        screenshots.append(str(first_screen))
        full_page = QA_DIR / "mobile-full.png"
        page.screenshot(path=str(full_page), full_page=True)
        screenshots.append(str(full_page))
        figures = page.locator("#output figure")
        images = page.locator("#output img")
        for i in range(images.count()):
            image = images.nth(i)
            image.scroll_into_view_if_needed()
            target = image.locator("xpath=ancestor::figure[1]")
            if not target.count():
                target = image
            output_path = QA_DIR / f"mobile-image-{i + 1}.png"
            target.screenshot(path=str(output_path))
            screenshots.append(str(output_path))
        checks = {
            "viewport_430px": metrics["viewport_width"] == WIDTH,
            "no_document_overflow": metrics["document_scroll_width"] <= WIDTH,
            "no_body_overflow": metrics["body_scroll_width"] <= WIDTH,
            "no_overflowing_content_elements": not metrics["overflowing_elements"],
            "three_inline_images": len(metrics["inline_images"]) == 3,
            "all_inline_images_loaded": len(metrics["inline_images"]) == 3 and all(
                image["loaded"] for image in metrics["inline_images"]
            ),
            "no_placeholders": not metrics["unresolved_placeholders"],
        }
        result = {
            "verified_at": datetime.now(timezone.utc).isoformat(),
            "success": all(checks.values()),
            "browser": "Google Chrome headless through Playwright",
            "html": str(HTML_PATH),
            "viewport": {"width": WIDTH, "height": HEIGHT},
            "checks": checks,
            "metrics": metrics,
            "screenshots": screenshots,
            "visual_review": "Screenshots require visual inspection before delivery.",
        }
        output = QA_DIR / "mobile-qa.json"
        output.write_text(json.dumps(result, ensure_ascii=False, indent=2))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if not result["success"]:
            sys.exit(1)
    finally:
        browser.close()
