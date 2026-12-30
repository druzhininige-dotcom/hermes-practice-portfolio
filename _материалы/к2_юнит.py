# -*- coding: utf-8 -*-
"""Карточка 2 — юнит-экономика: цена, комиссия, логистика, реклама, маржа, цена входа.
Все числа читаются из KOBOR_юнит-экономика.xlsx (никаких вписанных руками)."""
import sys
import pathlib
from openpyxl import load_workbook

sys.path.insert(0, r"D:\файлы Гермес\25_Портфолио\_материалы")
from генератор import шапка, страница, снять

ФАЙЛ = r"D:\файлы Гермес\KOBOR\KOBOR_юнит-экономика.xlsx"
wb = load_workbook(ФАЙЛ, data_only=True)
расчёт, сценарии = wb["2.Расчёт"], wb["3.Сценарии"]

# ── блок «Крупный габарит» с листа «Расчёт» ────────────────────────────────
блок, в_блоке = {}, False
for r in расчёт.iter_rows(values_only=True):
    first = str(r[0]).strip() if r[0] else ""
    if first.startswith("Крупный габарит"):
        в_блоке = True
        continue
    if в_блоке and first.startswith("Средний габарит"):
        break
    if в_блоке and r[0] and r[1] is not None and isinstance(r[1], (int, float)):
        блок[first] = [r[1], r[2], r[3]]

# ── обратные задачи (цена безубыточности) с листа «Сценарии» ───────────────
цены = {}
for r in сценарии.iter_rows(values_only=True):
    if r[0] and str(r[0]).startswith("Крупный габарит") and r[1] in ("WB-45", "Ozon-51", "ЯМ-51"):
        цены[r[1]] = [r[6], r[7]]

def руб(зн, минус_красным=True):
    if зн is None:
        return "—"
    з = f"{abs(зн):,.0f}".replace(",", " ")
    if зн < 0:
        return f'<span style="color:#c0392b">−{з} ₽</span>' if минус_красным else f"−{з} ₽"
    return f"{з} ₽"

СТРОКИ = [
    ("Цена для покупателя", "Цена для покупателя", False),
    ("Комиссия площадки", "Комиссия площадки", False),
    ("Эквайринг", "Эквайринг", False),
    ("Сбор за отправление", "Сбор за отправление", False),
    ("A. Выплата площадки", "A. Выплата площадки", True),
    ("Доставка: рейс продавца", "Логистика: рейс продавца", False),
    ("Подъём без лифта", "Подъём без лифта", False),
    ("Упаковка / обрешётка", "Упаковка / обрешётка", False),
    ("Реклама", "Реклама (ДРР площадки)", False),
    ("Резерв возвратов", "Резерв возвратов", False),
    ("Резерв штрафов", "Резерв штрафов", False),
    ("B. Остаток после переменных", "B. Остаток после переменных", True),
    ("Налог с оборота", "Налог с оборота", False),
    ("C. Маржинальная прибыль", "C. Маржинальная прибыль", True),
]

thead = """<tr>
  <th style="width:34%;text-align:left">Показатель на одну продажу</th>
  <th>Wildberries · 45 %</th><th>Ozon · 51 %</th><th>Яндекс Маркет · 51 %</th></tr>"""

tbody = ""
for ключ, подпись, выделить in СТРОКИ:
    з = блок.get(ключ)
    if not з:
        continue
    фон = "background:#f4f7fb;" if выделить else ""
    жирный = "font-weight:700;" if выделить else ""
    цвет = "#142033"
    tbody += f'<tr style="{фон}"><td style="text-align:left;{жирный}color:{цвет}">{подпись}</td>'
    for в in з:
        tbody += f'<td style="{жирный}{фон}">{руб(в)}</td>'
    tbody += "</tr>"

tbody += ('<tr><td colspan="4" style="height:14px;background:#fff;border:none"></td></tr>')
tbody += ('<tr style="background:#fff8ec"><td style="text-align:left;font-weight:700;color:#8a5a00">'
          'Цена безубыточности (остаток B = 0)</td>')
for к in ("WB-45", "Ozon-51", "ЯМ-51"):
    tbody += f'<td style="font-weight:700;color:#8a5a00">{руб(цены[к][0])}</td>'
tbody += "</tr>"
tbody += ('<tr style="background:#fff8ec"><td style="text-align:left;font-weight:700;color:#8a5a00">'
          'Цена при прибыли 2 000 ₽ с продажи</td>')
for к in ("WB-45", "Ozon-51", "ЯМ-51"):
    tbody += f'<td style="font-weight:700;color:#8a5a00">{руб(цены[к][1])}</td>'
tbody += "</tr>"

минус = блок["B. Остаток после переменных"][0]
тело = f"""
<div class="panel">
  <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:24px">
    <div style="font-size:27px;font-weight:700">Товар 10 000 ₽ · крупный габарит 60×60×180, 60–90 кг · DBS</div>
    <div style="font-size:22px;color:#5d6b80">расчёт в Excel, формулы и источники — на отдельном листе</div>
  </div>
  <table style="width:100%;border-collapse:collapse;font-size:26px">
    <style>
      th {{ background:#1b2a41;color:#fff;padding:16px 12px;font-size:23px;font-weight:600;text-align:right; }}
      th:first-child {{ border-radius:12px 0 0 0; }}
      th:last-child {{ border-radius:0 12px 0 0; }}
      td {{ padding:13px 12px;text-align:right;border-bottom:1px solid #e9eef5; }}
    </style>
    <thead>{thead}</thead>
    <tbody>{tbody}</tbody>
  </table>
  <div style="margin-top:26px;background:#fdecea;border-left:6px solid #c0392b;border-radius:0 12px 12px 0;padding:20px 26px;font-size:26px;line-height:1.45">
    <b>Вывод расчёта:</b> при цене 10 000 ₽ продажа убыточна — на Wildberries остаток
    <b>{руб(минус).replace('</span>','</span>')}</b> с каждой продажи.
    Безубыточная цена входа — <b>{руб(цены['WB-45'][0])}</b> на WB и <b>{руб(цены['Ozon-51'][0])}</b> на Ozon.
  </div>
</div>
"""

html = страница(
    шапка("2", "Юнит-экономика",
          "цена · комиссия · логистика · реклама · резервы · маржа · цена входа"),
    тело,
    "«Считаю экономику до запуска: по какой цене товар живёт, а по какой — приносит убыток». "
    "<b>Все значения — из формул Excel-модели</b>, закупочные цены и названия клиентов скрыты.",
)
снять(html, "02_юнит_экономика")
