# -*- coding: utf-8 -*-
"""Карточка 1 — динамика оборота магазинов."""
import sys
sys.path.insert(0, r"D:\файлы Гермес\25_Портфолио\_материалы")
from генератор import шапка, страница, снять

# Значения взяты из формулировки результата самого пользователя:
# оборот магазинов 2,5 млн ₽/мес → 6,8 млн ₽/мес за 6 месяцев.
СТАРТ, ФИНИШ, МЕСЯЦЕВ = 2.5, 6.8, 6
рост = ФИНИШ / СТАРТ
процент = (рост - 1) * 100

Ш, В = 980, 470          # поле графика
Л, П, ВЕРХ, НИЗ = 92, 40, 40, 66
макс = 8.0
def X(м):  return Л + (Ш - Л - П) * м / МЕСЯЦЕВ
def Y(зн): return ВЕРХ + (В - ВЕРХ - НИЗ) * (1 - зн / макс)

линия = f"M {X(0):.1f} {Y(СТАРТ):.1f} L {X(МЕСЯЦЕВ):.1f} {Y(ФИНИШ):.1f}"
заливка = f"{линия} L {X(МЕСЯЦЕВ):.1f} {Y(0):.1f} L {X(0):.1f} {Y(0):.1f} Z"
сетка = ""
for зн in (0, 2, 4, 6, 8):
    y = Y(зн)
    сетка += (f'<line x1="{Л}" y1="{y:.1f}" x2="{Ш-П}" y2="{y:.1f}" stroke="#e4e9f0" stroke-width="2"/>'
              f'<text x="{Л-18}" y="{y+8:.1f}" text-anchor="end" font-size="24" fill="#8b95a6">{зн}</text>')
подписи = ""
for м, зн, якорь, дх in ((0, СТАРТ, "start", 22), (МЕСЯЦЕВ, ФИНИШ, "end", -22)):
    подписи += (f'<circle cx="{X(м):.1f}" cy="{Y(зн):.1f}" r="13" fill="#e8912d" stroke="#fff" stroke-width="5"/>'
                f'<text x="{X(м)+дх:.1f}" y="{Y(зн)-24:.1f}" text-anchor="{якорь}" font-size="30" font-weight="700" fill="#142033">{str(зн).replace(".", ",")} млн ₽</text>')

тело = f"""
<div class="panel" style="display:flex;gap:56px;align-items:center">
  <div style="flex:0 0 470px">
    <div style="font-size:23px;color:#5d6b80;letter-spacing:.4px;text-transform:uppercase;margin-bottom:14px">Оборот магазинов</div>
    <div style="display:flex;align-items:baseline;gap:16px">
      <div style="font-size:66px;font-weight:700;letter-spacing:-2px">2,5</div>
      <div style="font-size:40px;color:#8b95a6">→</div>
      <div style="font-size:66px;font-weight:700;letter-spacing:-2px;color:#e8912d">6,8</div>
      <div style="font-size:28px;color:#5d6b80;padding-bottom:10px">млн ₽/мес</div>
    </div>
    <div style="margin-top:26px;display:inline-block;background:#1b2a41;color:#fff;border-radius:14px;padding:14px 22px;font-size:25px;font-weight:600;white-space:nowrap">
      рост ×{f"{рост:.1f}".replace(".", ",")} · +{процент:.0f} % за 6 месяцев
    </div>
    <div style="margin-top:26px;font-size:22px;line-height:1.55;color:#5d6b80">
      Два канала: Wildberries и Ozon.<br>Показаны первый и последний месяц периода.
    </div>
  </div>
  <div style="flex:1">
    <svg width="{Ш}" height="{В}" viewBox="0 0 {Ш} {В}">
      <defs>
        <linearGradient id="заливка" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stop-color="#e8912d" stop-opacity=".28"/>
          <stop offset="1" stop-color="#e8912d" stop-opacity="0"/>
        </linearGradient>
      </defs>
      {сетка}
      <text x="{Л-18}" y="{ВЕРХ-16}" text-anchor="end" font-size="21" fill="#8b95a6">млн ₽</text>
      <path d="{заливка}" fill="url(#заливка)"/>
      <path d="{линия}" fill="none" stroke="#e8912d" stroke-width="7" stroke-linecap="round"/>
      {подписи}
      <text x="{X(0)}" y="{В-20}" text-anchor="middle" font-size="23" fill="#5d6b80">1-й месяц</text>
      <text x="{X(МЕСЯЦЕВ)}" y="{В-20}" text-anchor="middle" font-size="23" fill="#5d6b80">6-й месяц</text>
    </svg>
  </div>
</div>
"""

html = страница(
    шапка("1", "Рост магазина на маркетплейсах",
          "Wildberries + Ozon · бытовая химия, товары для дома, техника"),
    тело,
    "«Оборот магазинов за 6 месяцев». <b>Источник — отчёты из личных кабинетов Wildberries и Ozon.</b> "
    "Названия магазинов и часть показателей скрыты по NDA.",
)
снять(html, "01_рост_оборота")
