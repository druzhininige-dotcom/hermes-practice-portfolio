# -*- coding: utf-8 -*-
"""Генератор карточек портфолио: HTML → PNG (Playwright).
Каждая карточка: номер, заголовок, содержимое, подпись снизу.
"""
import pathlib
import sys
from playwright.sync_api import sync_playwright

ПАПКА = pathlib.Path(r"D:\файлы Гермес\25_Портфолио\_материалы")
ГОТОВО = pathlib.Path(r"D:\файлы Гермес\25_Портфолио\скриншоты_портфолио")
ГОТОВО.mkdir(parents=True, exist_ok=True)

ОБЩИЙ_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: "Segoe UI", -apple-system, Roboto, Arial, sans-serif;
  background: #eef1f5; color: #142033; -webkit-font-smoothing: antialiased;
}
.card { width: 1800px; background: #eef1f5; }
.head {
  display: flex; align-items: center; gap: 22px;
  padding: 40px 64px 26px;
}
.num {
  width: 62px; height: 62px; border-radius: 16px; flex: 0 0 auto;
  background: #1b2a41; color: #fff; font-size: 32px; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
}
.ttl { font-size: 40px; font-weight: 700; letter-spacing: -0.5px; }
.ttl small { display: block; font-size: 21px; font-weight: 400; color: #5d6b80; margin-top: 6px; letter-spacing: 0; }
.stage { padding: 0 64px; }
.panel {
  background: #fff; border-radius: 26px; padding: 44px 48px;
  box-shadow: 0 18px 50px rgba(20, 32, 51, .10);
}
.cap {
  margin: 26px 64px 44px; padding-left: 22px; border-left: 6px solid #e8912d;
  font-size: 27px; line-height: 1.35; color: #33415c;
}
.cap b { color: #142033; }
"""


def страница(заголовок_html, тело, подпись, ширина=1800):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8">
<style>{ОБЩИЙ_CSS}
.card {{ width: {ширина}px; }}
</style></head><body>
<div class="card">
  {заголовок_html}
  <div class="stage">{тело}</div>
  <div class="cap">{подпись}</div>
</div></body></html>"""


def шапка(номер, заголовок, подзаголовок=""):
    п = f'<small>{подзаголовок}</small>' if подзаголовок else ""
    return f'<div class="head"><div class="num">{номер}</div><div class="ttl">{заголовок}{п}</div></div>'


def снять(html, имя, ширина=1800, ожидание=1200):
    файл = ПАПКА / f"_{имя}.html"
    файл.write_text(html, encoding="utf-8")
    путь = ГОТОВО / f"{имя}.png"
    with sync_playwright() as п:
        бр = п.chromium.launch(channel="chrome", headless=True)
        стр = бр.new_page(viewport={"width": ширина + 40, "height": 900}, device_scale_factor=2)
        стр.goto(файл.as_uri(), wait_until="load")
        стр.wait_for_timeout(ожидание)
        блок = стр.locator(".card").first
        блок.screenshot(path=str(путь))
        высота = блок.bounding_box()["height"]
        бр.close()
    print(f"{имя}.png  {ширина}×{int(высота)}  {путь.stat().st_size // 1024} КБ")
    return путь
