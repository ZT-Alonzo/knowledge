"""
Generate two print-ready A4 PDFs for the 2027 New Year Baoding Family Trip
& Paleozoological Museum of China Explorer Journal:
  1. baoding_2027_A4_handbook.pdf        (6-page full A4 printable handbook & check-in journal)
  2. baoding_2027_A4_to_A6_binder.pdf    (3-page A4 4-up -> cut into 12 A6 105x148mm cards
                                          with top 19-38-19mm punch guides for the 3D-printed A6 binder!)
"""

import os
import subprocess

OUT_DIR = "/mnt/storage01/alonzo/bvac/baoding_2027"
os.makedirs(OUT_DIR, exist_ok=True)

# Clean vector icons (inline SVG, print-sharp in both color and B&W)
SVG_FOSSIL = '''<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 12c0-1.5 1.2-2.5 2.5-2.5 2 0 3.2 1.8 3.2 3.8 0 3-2.5 5.2-5.5 5.2-4 0-7-3.2-7-7.2C5.2 6.5 8.8 3 13.5 3c4.5 0 7.5 3.3 7.5 7.5"/><path d="M12 12l2 6.5M12 12l-5 3.5M12 12l-4-5M12 12l4-6"/></svg>'''
SVG_COMPASS = '''<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><polygon points="15.5,8.5 13.5,13.5 8.5,15.5 10.5,10.5" fill="currentColor" opacity="0.25"/><polygon points="15.5,8.5 13.5,13.5 8.5,15.5 10.5,10.5"/></svg>'''
SVG_STAR = '''<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8"><polygon points="12,2.5 15,8.8 22,9.7 16.9,14.5 18.2,21.5 12,18.1 5.8,21.5 7.1,14.5 2,9.7 9,8.8"/></svg>'''

# =============================================================================
# 1. FULL A4 6-PAGE PRINTABLE HANDBOOK & CHECK-IN JOURNAL
# =============================================================================
A4_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>2027 元旦保定亲子自驾攻略 & 中国古动物馆探险手帐 (A4打印版)</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }}
  body {{
    font-family: "Noto Sans CJK SC", "WenQuanYi Zen Hei", sans-serif;
    color: #1F2933;
    background: #FFFFFF;
    font-size: 9.5pt;
    line-height: 1.48;
  }}
  .page {{
    width: 210mm;
    height: 297mm;
    padding: 13mm 14mm 12mm 14mm;
    position: relative;
    overflow: hidden;
    page-break-after: always;
    background: #FFFFFF;
  }}
  .page:last-child {{
    page-break-after: auto;
  }}

  /* Header & Footer */
  .page-top {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1.8px solid #1E3A2F;
    padding-bottom: 3.5mm;
    margin-bottom: 5mm;
  }}
  .page-top-title {{
    font-family: "Noto Serif CJK SC", serif;
    font-size: 13pt;
    font-weight: 700;
    color: #1E3A2F;
    display: flex;
    align-items: center;
    gap: 6px;
  }}
  .page-top-tag {{
    font-size: 8.5pt;
    color: #B85D19;
    font-weight: 700;
    letter-spacing: 0.5px;
    background: #FDF3E7;
    border: 1px solid #E8C59E;
    padding: 1.2mm 3.5mm;
    border-radius: 12px;
  }}
  .page-footer {{
    position: absolute;
    bottom: 8mm;
    left: 14mm;
    right: 14mm;
    display: flex;
    justify-content: space-between;
    font-size: 8pt;
    color: #6B7280;
    border-top: 0.8px dashed #CBD5E1;
    padding-top: 2mm;
  }}

  /* Hero Banner (Page 1) */
  .hero {{
    background: #1E3A2F;
    color: #FFFFFF;
    border-radius: 10px;
    padding: 5.2mm 7mm;
    margin-bottom: 3.5mm;
    position: relative;
  }}
  .hero-sub {{
    font-size: 8.5pt;
    letter-spacing: 1.5px;
    color: #F4C48E;
    font-weight: 700;
    margin-bottom: 2mm;
  }}
  .hero h1 {{
    font-family: "Noto Serif CJK SC", serif;
    font-size: 19pt;
    line-height: 1.25;
    margin-bottom: 3mm;
  }}
  .hero-meta {{
    display: flex;
    gap: 5mm;
    flex-wrap: wrap;
    font-size: 8.8pt;
    color: #E2EFE9;
  }}
  .hero-meta span {{
    background: rgba(255,255,255,0.12);
    padding: 1mm 3mm;
    border-radius: 4px;
  }}

  /* Section Titles */
  .sec-title {{
    font-family: "Noto Serif CJK SC", serif;
    font-size: 11pt;
    font-weight: 700;
    color: #1E3A2F;
    margin: 4mm 0 2.5mm 0;
    display: flex;
    align-items: center;
    gap: 6px;
  }}
  .sec-title::before {{
    content: "";
    display: inline-block;
    width: 3.5mm;
    height: 3.5mm;
    background: #B85D19;
    border-radius: 2px;
  }}

  /* Boxes & Grids */
  .grid-2 {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 4mm;
  }}
  .grid-3 {{
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 3mm;
  }}
  .card {{
    background: #F8F6F0;
    border: 1px solid #DDD6C5;
    border-radius: 8px;
    padding: 3.5mm 4mm;
  }}
  .card-white {{
    background: #FFFFFF;
    border: 1.2px solid #CBD5E1;
    border-radius: 8px;
    padding: 3.5mm 4mm;
  }}
  .tip-list {{
    list-style: none;
    font-size: 8.8pt;
  }}
  .tip-list li {{
    margin-bottom: 1.6mm;
    padding-left: 4.5mm;
    position: relative;
  }}
  .tip-list li::before {{
    content: "▪";
    color: #B85D19;
    position: absolute;
    left: 0;
    font-weight: bold;
  }}

  /* Timeline */
  .day-header {{
    background: #2C6E75;
    color: #FFFFFF;
    font-weight: 700;
    font-size: 9.8pt;
    padding: 1.8mm 3.5mm;
    border-radius: 6px;
    margin-bottom: 2.5mm;
  }}
  .day-header.day2 {{
    background: #B85D19;
  }}
  .tl-item {{
    display: flex;
    gap: 2.5mm;
    margin-bottom: 1.4mm;
    font-size: 8.3pt;
    line-height: 1.38;
    align-items: flex-start;
  }}
  .tl-time {{
    flex: 0 0 22mm;
    font-weight: 700;
    color: #1E3A2F;
    background: #EAE5D8;
    text-align: center;
    padding: 0.6mm 1mm;
    border-radius: 4px;
    font-size: 8pt;
  }}
  .tl-body {{
    flex: 1;
  }}
  .tl-body strong {{
    color: #111827;
  }}

  /* Budget bar */
  .budget-bar {{
    margin-top: 3.5mm;
    background: #FDF3E7;
    border: 1.2px solid #E5B985;
    border-radius: 8px;
    padding: 2.8mm 4mm;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 8.8pt;
  }}
  .budget-total {{
    font-weight: 700;
    color: #B85D19;
    font-size: 10.5pt;
    white-space: nowrap;
    margin-left: 4mm;
  }}

  /* Passport Banner (Page 2) */
  .passport {{
    border: 2px solid #1E3A2F;
    border-radius: 10px;
    padding: 4.5mm 6mm;
    background: #F8F6F0;
    margin-bottom: 4.5mm;
  }}
  .passport-head {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 3mm;
  }}
  .passport-title {{
    font-family: "Noto Serif CJK SC", serif;
    font-size: 15pt;
    font-weight: 700;
    color: #1E3A2F;
  }}
  .passport-en {{
    font-size: 8.5pt;
    color: #B85D19;
    font-weight: 700;
  }}
  .passport-fields {{
    display: flex;
    gap: 6mm;
    font-size: 9.5pt;
    margin-bottom: 2.5mm;
  }}
  .blank {{
    display: inline-block;
    border-bottom: 1.2px solid #4B5563;
    min-width: 28mm;
    height: 4.5mm;
  }}
  .polite-note {{
    font-size: 8.3pt;
    color: #2C6E75;
    background: #E8F3F4;
    padding: 1.2mm 3mm;
    border-radius: 5px;
    display: inline-block;
  }}

  /* 5 Hall Stamp Cards */
  .hall-row {{
    display: flex;
    align-items: center;
    gap: 3.5mm;
    border: 1.1px solid #D1D5DB;
    border-radius: 8px;
    padding: 2.5mm 3.5mm;
    margin-bottom: 2.3mm;
    background: #FFFFFF;
  }}
  .hall-num {{
    flex: 0 0 11mm;
    height: 11mm;
    border-radius: 6px;
    background: #1E3A2F;
    color: #FFFFFF;
    font-weight: 700;
    font-size: 9pt;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    line-height: 1.1;
  }}
  .hall-info {{
    flex: 1;
    font-size: 8.6pt;
  }}
  .hall-info .h-title {{
    font-weight: 700;
    color: #1E3A2F;
    font-size: 9.5pt;
  }}
  .hall-info .h-en {{
    color: #6B7280;
    font-size: 8pt;
    font-weight: 400;
    margin-left: 4px;
  }}
  .stamp-circle {{
    flex: 0 0 16mm;
    height: 16mm;
    border: 1.5px dashed #B85D19;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    font-size: 7pt;
    color: #B85D19;
    line-height: 1.15;
    background: #FFFBF5;
  }}

  /* 12 Vocab Cards */
  .vocab-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 2.5mm;
  }}
  .vocab-card {{
    border: 1px solid #D6CFC0;
    border-radius: 6px;
    padding: 2.2mm 2.8mm;
    background: #FBF9F4;
  }}
  .vocab-en {{
    font-weight: 700;
    font-size: 9.5pt;
    color: #1E3A2F;
  }}
  .vocab-ph {{
    font-size: 7.4pt;
    color: #6B7280;
    margin-left: 3px;
  }}
  .vocab-cn {{
    font-size: 8pt;
    color: #374151;
    margin-top: 0.6mm;
  }}

  /* 8 Treasures (Pages 3 & 4: 4 per page, spacious & fun!) */
  .treasure-card {{
    border: 1.4px solid #C9C1B0;
    border-radius: 9px;
    padding: 3.8mm 4.5mm;
    margin-bottom: 4mm;
    background: #FFFFFF;
    position: relative;
  }}
  .treasure-top {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 2mm;
  }}
  .t-badge {{
    display: inline-block;
    background: #B85D19;
    color: #FFFFFF;
    font-weight: 700;
    font-size: 8.5pt;
    padding: 0.6mm 2.8mm;
    border-radius: 4px;
    margin-right: 5px;
  }}
  .t-name {{
    font-family: "Noto Serif CJK SC", serif;
    font-size: 11.5pt;
    font-weight: 700;
    color: #1E3A2F;
  }}
  .t-en {{
    font-size: 8.2pt;
    color: #2C6E75;
    font-weight: 700;
    margin-left: 4px;
  }}
  .t-hall {{
    font-size: 7.8pt;
    color: #6B7280;
    background: #F3F4F6;
    padding: 0.8mm 2.5mm;
    border-radius: 10px;
  }}
  .t-body {{
    display: flex;
    gap: 4mm;
    align-items: center;
  }}
  .t-main {{
    flex: 1;
  }}
  .t-desc {{
    font-size: 8.8pt;
    color: #1F2933;
    margin-bottom: 2mm;
  }}
  .t-tip {{
    font-size: 8.3pt;
    color: #2C6E75;
    background: #EEF6F7;
    border-left: 2.5px solid #2C6E75;
    padding: 1.2mm 2.8mm;
    border-radius: 0 4px 4px 0;
    margin-bottom: 2.2mm;
  }}
  .t-task {{
    font-size: 8.9pt;
    font-weight: 700;
    color: #9A3412;
    background: #FFF7ED;
    border: 1px dashed #FDBA74;
    padding: 1.8mm 3mm;
    border-radius: 5px;
  }}
  .t-check {{
    flex: 0 0 18mm;
    height: 18mm;
    border: 1.8px dashed #1E3A2F;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-size: 7.2pt;
    color: #1E3A2F;
    font-weight: 700;
    background: #F8F6F0;
    text-align: center;
    line-height: 1.2;
  }}

  /* Page 5: Eras, Fun Facts, Extinction Message, 5 Phrases */
  .era-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 3.5mm;
    margin-bottom: 4mm;
  }}
  .era-card {{
    border-radius: 8px;
    padding: 3.5mm;
    border: 1.2px solid #D1D5DB;
    background: #F8F6F0;
  }}
  .era-tag {{
    font-size: 7.8pt;
    font-weight: 700;
    color: #FFFFFF;
    background: #1E3A2F;
    display: inline-block;
    padding: 0.6mm 2.5mm;
    border-radius: 4px;
    margin-bottom: 1.5mm;
  }}
  .era-tag.jur {{ background: #B85D19; }}
  .era-tag.cre {{ background: #2C6E75; }}
  .era-name {{
    font-family: "Noto Serif CJK SC", serif;
    font-size: 10.5pt;
    font-weight: 700;
    color: #111827;
    margin-bottom: 1.5mm;
  }}
  .fact-box {{
    background: #FFFBF2;
    border: 1.3px solid #E8C59E;
    border-radius: 8px;
    padding: 3.5mm 4.5mm;
    margin-bottom: 4.5mm;
  }}
  .fact-item {{
    font-size: 9pt;
    margin-bottom: 2mm;
  }}
  .fact-item:last-child {{ margin-bottom: 0; }}
  .earth-msg {{
    border: 1.5px solid #2C6E75;
    border-radius: 9px;
    padding: 4mm 5mm;
    background: #F2F9F9;
    margin-bottom: 4.5mm;
  }}
  .write-line {{
    border-bottom: 1.2px dashed #64748B;
    height: 9mm;
    margin-top: 1.5mm;
  }}
  .phrase-item {{
    display: flex;
    align-items: center;
    gap: 3mm;
    padding: 2.2mm 3.5mm;
    border-bottom: 0.8px solid #E5E7EB;
    font-size: 9.2pt;
  }}
  .phrase-item:last-child {{ border-bottom: none; }}
  .phrase-num {{
    width: 6mm;
    height: 6mm;
    border-radius: 50%;
    background: #1E3A2F;
    color: #FFFFFF;
    font-size: 8pt;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
  }}

  /* Page 6: Challenge, Sketchbook, Certificate */
  .match-grid {{
    display: grid;
    grid-template-columns: 1fr 1.6fr;
    gap: 3mm;
    font-size: 8.8pt;
    padding: 2mm 3mm;
  }}
  .match-col div {{
    padding: 1.5mm 0;
  }}
  .tf-list {{
    list-style: none;
    font-size: 8.8pt;
  }}
  .tf-list li {{
    padding: 1.5mm 0;
    display: flex;
    justify-content: space-between;
    border-bottom: 0.6px dashed #E5E7EB;
  }}
  .tf-list li:last-child {{ border-bottom: none; }}
  .sketch-box {{
    border: 1.8px dashed #1E3A2F;
    border-radius: 10px;
    height: 76mm;
    background: #FCFBFA;
    padding: 3mm 4mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    margin-bottom: 4.5mm;
  }}
  .cert-box {{
    border: 2.5px double #B85D19;
    border-radius: 10px;
    padding: 4.5mm 6mm;
    background: #FFFBF4;
    text-align: center;
  }}
  .cert-title {{
    font-family: "Noto Serif CJK SC", serif;
    font-size: 13pt;
    font-weight: 700;
    color: #B85D19;
    margin-bottom: 2mm;
  }}
  .ans-key {{
    font-size: 7.2pt;
    color: #9CA3AF;
    text-align: right;
    margin-top: 2mm;
    transform: rotate(180deg);
  }}
</style>
</head>
<body>

<!-- ==================== PAGE 1: 封面 & 保定 2 天 1 晚自驾攻略 ==================== -->
<section class="page">
  <div class="hero">
    <div class="hero-sub">2027 NEW YEAR FAMILY ROAD TRIP &amp; MUSEUM HANDBOOK</div>
    <h1>2027 元旦保定亲子自驾攻略<br>&amp; 中国古动物馆探险手帐</h1>
    <div class="hero-meta">
      <span>👨‍👩‍👦 两大一小（9岁小朋友）</span>
      <span>🗓️ 2 天 1 晚轻松游</span>
      <span>🚗 北京 ↔ G4 京港澳高速 ↔ 保定（单程 1.5~2h）</span>
    </div>
  </div>

  <div class="sec-title">一、行前准备与实用提醒</div>
  <div class="card">
    <ul class="tip-list">
      <li><strong>门票预约：</strong>提前在微信公众号「<strong>中国古动物馆保定自然博物馆</strong>」实名预约（成人 40 元，9 岁小朋友享优待亦需实名预约），优先选 <strong>Day 2 下午场</strong>（逛完直接上高速返京最顺；若仅剩上午场则对调 Day 2 行程）。</li>
      <li><strong>证件物品：</strong>带齐大人身份证 + 孩子身份证（或户口本照片）；馆内可存包、有直饮水，带上保温杯、小零食和一支顺手的笔（填手帐用）。</li>
      <li><strong>穿衣建议：</strong>保定室内外温差大，采用「洋葱式」穿法（保暖内搭 + 卫衣/毛衣 + 羽绒服），进暖气馆方便脱外套。</li>
      <li><strong>已订酒店：</strong><strong>保定深圳园美仑美奂酒店</strong>（莲池区深圳园创智路 199 号，紧邻中国古动物馆与东侧 G4 高速口，距老城约 20~25 分钟车程）。</li>
    </ul>
  </div>

  <div class="sec-title">二、2 天 1 晚轻松行程总览</div>
  <div class="grid-2">
    <div class="card-white">
      <div class="day-header">Day 1｜穿越清代官署 + 漫步直隶第一街</div>
      <div class="tl-item">
        <div class="tl-time">09:30-11:30</div>
        <div class="tl-body"><strong>北京出发自驾</strong>：走京港澳高速（G4）直达保定，路况顺畅约 1.5~2 小时。</div>
      </div>
      <div class="tl-item">
        <div class="tl-time">11:30-13:00</div>
        <div class="tl-body"><strong>保定驴火（可先到酒店放行李）</strong>：推荐<strong>闫家 / 永茂 / 三春驴肉火烧</strong>（现烤圆火烧配肥瘦；娃点纯瘦 + 小米粥/驴杂汤）；备选<strong>白运章包子铺</strong>。</div>
      </div>
      <div class="tl-item">
        <div class="tl-time">13:30-14:50</div>
        <div class="tl-body"><strong>直隶总督署</strong>（35 元，16:30 停入）：清代省级衙署，必看大堂前<strong>「公生明」戒石坊</strong>（源自《荀子》“公生明，偏生暗”；背面刻《戒石铭》“尔俸尔禄，民脂民膏；下民易虐，上天难欺”）。</div>
      </div>
      <div class="tl-item">
        <div class="tl-time">15:00-15:40</div>
        <div class="tl-body"><strong>古莲花池</strong>（步行 5 分钟，约 30 元，17:30 闭园）：十大名园之一，清代皇帝行宫 + 莲池书院。</div>
      </div>
      <div class="tl-item">
        <div class="tl-time">15:50-16:25</div>
        <div class="tl-body"><strong>大慈阁</strong>（步行 5 分钟，免门票/登阁约 10 元，16:30 停入）：“不到大慈阁，何曾到保定”，1227 年建阁，2027 刚好迎 <strong>800 周年</strong>！</div>
      </div>
      <div class="tl-item">
        <div class="tl-time">16:30-18:30</div>
        <div class="tl-body"><strong>保定西大街</strong>（步行 5 分钟，免费）：直隶第一街，从黄昏逛到约 17:30 灯笼亮灯，元旦氛围拉满。</div>
      </div>
      <div class="tl-item">
        <div class="tl-time">18:30-20:00</div>
        <div class="tl-body"><strong>晚餐 + 回酒店</strong>：推荐<strong>直隶安家罩饼</strong>或官府菜（李鸿章烩菜、锅包肘子、白肉罩饼、总督豆腐）；饭后开车约 20 分钟回美仑美奂深圳园酒店休息。</div>
      </div>
    </div>

    <div class="card-white">
      <div class="day-header day2">Day 2｜绝美古戏楼 + 9 岁娃恐龙天堂 → 返京</div>
      <div class="tl-item">
        <div class="tl-time">08:30-09:30</div>
        <div class="tl-body"><strong>酒店自然醒 + 早餐</strong>：不赶早、精力满格迎接恐龙日！</div>
      </div>
      <div class="tl-item">
        <div class="tl-time">09:45-11:00</div>
        <div class="tl-body"><strong>淮军公所</strong>（距酒店车程约 20 分钟，约 25 元，冬季 9:00-17:00，16:30 停入）：李鸿章主持修建，徽派马头墙 + 精美砖雕 + <strong>全国现存最大清代室内大戏楼</strong>，人少出片。</div>
      </div>
      <div class="tl-item">
        <div class="tl-time">11:15-12:15</div>
        <div class="tl-body"><strong>返回东侧吃午餐</strong>：开车回深圳园/中国古动物馆附近（约 20 分钟），吃饱再入馆。</div>
      </div>
      <div class="tl-item">
        <div class="tl-time">12:30-15:30</div>
        <div class="tl-body"><strong>中国古动物馆（保定自然博物馆）</strong>：全室内暖气 + 超大停车场！按手帐打卡五大展厅（地球脉动→远古海洋→恐龙帝国→哺乳新生→灭绝之殇），可关注球幕/5D 恐龙影院或儿童语音导览。</div>
      </div>
      <div class="tl-item">
        <div class="tl-time">15:30-17:30</div>
        <div class="tl-body"><strong>直接上 G4 高速返京</strong>：博物馆紧邻东侧高速口，不进市区堵车，天黑前轻松到家。</div>
      </div>
    </div>
  </div>

  <div class="budget-bar">
    <div><strong>参考预算（一家三口）：</strong> 油费+过路费约 260 元 ｜ 酒店 1 晚 300~450 元 ｜ 门票 250~300 元 ｜ 餐饮小吃约 450 元</div>
    <div class="budget-total">合计 ≈ 1300~1500 元</div>
  </div>

  <div class="page-footer">
    <span>2027 元旦保定亲子自驾攻略 &amp; 探险手帐</span>
    <span>第 1 页 / 共 6 页 · 行程总览</span>
  </div>
</section>

<!-- ==================== PAGE 2: 探险家通行证 + 五大展厅打卡 + 12词卡 ==================== -->
<section class="page">
  <div class="page-top">
    <div class="page-top-title">{SVG_COMPASS} 小小古生物学家探险手帐 · 通行证与展厅打卡</div>
    <div class="page-top-tag">JUNIOR PALEONTOLOGIST</div>
  </div>

  <div class="passport">
    <div class="passport-head">
      <div class="passport-title">探险家通行证 · Explorer Pass</div>
      <div class="passport-en">2027 元旦中国古动物馆特别任务</div>
    </div>
    <div class="passport-fields">
      <div>探险家姓名：<span class="blank"></span></div>
      <div>日期：<span class="blank" style="min-width:24mm;"></span></div>
      <div>同行伙伴：<span class="blank" style="min-width:30mm;"></span></div>
    </div>
    <div class="polite-note">📌 文明探险守则：拍照不开闪光灯，不触摸珍贵真化石，安静倾听亿万年前的秘密哦！</div>
  </div>

  <div class="sec-title">一、五大常设展厅打卡地图（按推荐参观动线）</div>
  <div class="hall-row">
    <div class="hall-num">第1站</div>
    <div class="hall-info">
      <div class="h-title">地球脉动展厅 <span class="h-en">Pulse of the Earth</span></div>
      <div>宇宙与地球如何诞生？这里有酷炫矿石、天外陨石、喜马拉雅岩石，以及证明大陆漂移的<strong>水龙兽</strong>！</div>
    </div>
    <div class="stamp-circle">打卡<br>盖章/✓</div>
  </div>
  <div class="hall-row">
    <div class="hall-num" style="background:#2C6E75;">第2站</div>
    <div class="hall-info">
      <div class="h-title">远古海洋展厅 <span class="h-en">Ancient Ocean</span></div>
      <div>最早的生命来自大海！看生命怎样从水里走向陆地，寻找“地球第一张脸”——<strong>奇迹秀山鱼</strong>！</div>
    </div>
    <div class="stamp-circle">打卡<br>盖章/✓</div>
  </div>
  <div class="hall-row">
    <div class="hall-num" style="background:#B85D19;">第3站</div>
    <div class="hall-info">
      <div class="h-title">恐龙帝国展厅 <span class="h-en">Empire of Dinosaurs</span></div>
      <div>全馆最震撼大厅！巨型<strong>马门溪龙</strong>、头号镇馆之宝<strong>董氏中华猛龙</strong>、<strong>五彩冠龙</strong>与 3D <strong>天山哈密翼龙蛋</strong>都在这儿！</div>
    </div>
    <div class="stamp-circle">打卡<br>盖章/✓</div>
  </div>
  <div class="hall-row">
    <div class="hall-num" style="background:#5B4B8A;">第4站</div>
    <div class="hall-info">
      <div class="h-title">哺乳新生展厅 <span class="h-en">Age of Mammals</span></div>
      <div>恐龙灭绝后谁称霸地球？走进冰河时代，邂逅巨型<strong>猛犸象</strong>和世界脸最长的<strong>埃氏马</strong>！</div>
    </div>
    <div class="stamp-circle">打卡<br>盖章/✓</div>
  </div>
  <div class="hall-row">
    <div class="hall-num" style="background:#475569;">第5站</div>
    <div class="hall-info">
      <div class="h-title">灭绝之殇展厅 <span class="h-en">Lessons of Extinction</span></div>
      <div>认识地球历史上的生物大灭绝，学会珍惜并守护今天地球上的每一种野生动物朋友。</div>
    </div>
    <div class="stamp-circle">打卡<br>盖章/✓</div>
  </div>

  <div class="sec-title">二、车上热身：12 个古生物英文词卡（路上考考爸妈！）</div>
  <div class="vocab-grid">
    <div class="vocab-card"><span class="vocab-en">1. Fossil</span><span class="vocab-ph">/ˈfɒsl/</span><div class="vocab-cn"><strong>化石</strong>：变成石头的远古生命痕迹</div></div>
    <div class="vocab-card"><span class="vocab-en">2. Skeleton</span><span class="vocab-ph">/ˈskelɪtn/</span><div class="vocab-cn"><strong>骨架</strong>：支撑身体的全部骨头</div></div>
    <div class="vocab-card"><span class="vocab-en">3. Dinosaur</span><span class="vocab-ph">/ˈdaɪnəsɔː(r)/</span><div class="vocab-cn"><strong>恐龙</strong>：原意是“恐怖的蜥蜴”</div></div>
    <div class="vocab-card"><span class="vocab-en">4. Carnivore</span><span class="vocab-ph">/ˈkɑːnɪvɔː(r)/</span><div class="vocab-cn"><strong>肉食动物</strong>：牙齿尖尖的猎手</div></div>
    <div class="vocab-card"><span class="vocab-en">5. Herbivore</span><span class="vocab-ph">/ˈhɜːbɪvɔː(r)/</span><div class="vocab-cn"><strong>植食动物</strong>：吃树叶植物的动物</div></div>
    <div class="vocab-card"><span class="vocab-en">6. Evolution</span><span class="vocab-ph">/ˌiːvəˈluːʃn/</span><div class="vocab-cn"><strong>演化</strong>：生物亿万年慢慢变化</div></div>
    <div class="vocab-card"><span class="vocab-en">7. Extinction</span><span class="vocab-ph">/ɪkˈstɪŋkʃn/</span><div class="vocab-cn"><strong>灭绝</strong>：某种生物从地球消失</div></div>
    <div class="vocab-card"><span class="vocab-en">8. Mammoth</span><span class="vocab-ph">/ˈmæməθ/</span><div class="vocab-cn"><strong>猛犸象</strong>：冰河时代长毛大象</div></div>
    <div class="vocab-card"><span class="vocab-en">9. Skull</span><span class="vocab-ph">/skʌl/</span><div class="vocab-cn"><strong>头骨</strong>：保护大脑的头部骨骼</div></div>
    <div class="vocab-card"><span class="vocab-en">10. Meteorite</span><span class="vocab-ph">/ˈmiːtiəraɪt/</span><div class="vocab-cn"><strong>陨石</strong>：外太空掉到地球的石头</div></div>
    <div class="vocab-card"><span class="vocab-en">11. Ice Age</span><span class="vocab-ph">/aɪs eɪdʒ/</span><div class="vocab-cn"><strong>冰河时代</strong>：冰雪覆盖的时期</div></div>
    <div class="vocab-card"><span class="vocab-en">12. Paleontologist</span><span class="vocab-ph">/ˌpeɪliɒnˈtɒlədʒɪst/</span><div class="vocab-cn"><strong>古生物学家</strong>：Today I am one!</div></div>
  </div>

  <div class="page-footer">
    <span>小小古生物学家探险手帐 · 中国古动物馆</span>
    <span>第 2 页 / 共 6 页 · 展厅地图与词卡</span>
  </div>
</section>

<!-- ==================== PAGE 3: 8件镇馆之宝寻宝（No.1 ~ No.4） ==================== -->
<section class="page">
  <div class="page-top">
    <div class="page-top-title">{SVG_FOSSIL} 镇馆之宝寻宝清单（上）· No.1 ~ No.4</div>
    <div class="page-top-tag">TREASURE HUNT 1/2</div>
  </div>

  <div class="treasure-card">
    <div class="treasure-top">
      <div><span class="t-badge">No.1</span><span class="t-name">水龙兽</span><span class="t-en">Lystrosaurus · The Great Survivor</span></div>
      <div class="t-hall">地球脉动展厅</div>
    </div>
    <div class="t-body">
      <div class="t-main">
        <div class="t-desc">2.5 亿年前大灭绝里的“幸运冠军”，体长约 1 米，敦实得像只小猪！科学家在中国、非洲和南极洲都挖到过它，是<strong>远古地球大陆曾经连在一起</strong>的关键铁证。</div>
        <div class="t-tip">English Tip: "Lystrosaurus was a tough <strong>survivor</strong> (幸存者) across the ancient supercontinent!"</div>
        <div class="t-task">🎯 现场观察任务：仔细看看它的嘴巴前端，有几颗往下长的小獠牙？ &nbsp; 答：<span class="blank" style="min-width:14mm;"></span> 颗</div>
      </div>
      <div class="t-check">找到啦<br>✓ / 盖章</div>
    </div>
  </div>

  <div class="treasure-card">
    <div class="treasure-top">
      <div><span class="t-badge" style="background:#2C6E75;">No.2</span><span class="t-name">奇迹秀山鱼</span><span class="t-en">Miraculous Fish · Earliest Jawed Fish</span></div>
      <div class="t-hall">远古海洋展厅</div>
    </div>
    <div class="t-body">
      <div class="t-main">
        <div class="t-desc">生活在 4.36 亿年前，是世界<strong>最早头尾完整保存的有颌（有下巴）鱼类</strong>，被誉为“地球第一张脸”！全长其实只有约 <strong>3 厘米</strong>，一定要睁大眼睛仔细找哦。</div>
        <div class="t-tip">English Tip: "This tiny fish is our super ancient ancestor with a <strong>jaw</strong> (下巴)!"</div>
        <div class="t-task">🎯 现场观察任务：凑近展柜找一找，它和你的大拇指比，谁更长？ &nbsp; 答：<span class="blank" style="min-width:24mm;"></span></div>
      </div>
      <div class="t-check">找到啦<br>✓ / 盖章</div>
    </div>
  </div>

  <div class="treasure-card" style="border-color:#B85D19; background:#FFFDF9;">
    <div class="treasure-top">
      <div><span class="t-badge" style="background:#9A3412;">No.3 ★</span><span class="t-name">董氏中华猛龙</span><span class="t-en">Sinraptor dongi · Star Treasure</span></div>
      <div class="t-hall" style="background:#FEF3C7; color:#92400E; font-weight:700;">恐龙帝国展厅 · 头号镇馆之宝</div>
    </div>
    <div class="t-body">
      <div class="t-main">
        <div class="t-desc"><strong>全世界唯一接近完整保存的中华猛龙骨骼化石！</strong>体长约 7.6 米、身高近 3 米，是 1.6 亿年前侏罗纪奔跑极快的顶级肉食霸主，牙齿像锯齿刀片一样锋利。</div>
        <div class="t-tip">English Tip: "Sinraptor was a fast <strong>carnivore</strong> (肉食恐龙) with razor-sharp teeth!"</div>
        <div class="t-task">🎯 现场观察任务：观察它的前爪和强壮的后腿，它是靠两脚跑还是四脚跑？ &nbsp; 答：<span class="blank" style="min-width:20mm;"></span></div>
      </div>
      <div class="t-check" style="border-color:#B85D19; color:#B85D19;">头号宝藏<br>✓ / 盖章</div>
    </div>
  </div>

  <div class="treasure-card">
    <div class="treasure-top">
      <div><span class="t-badge">No.4</span><span class="t-name">马门溪龙</span><span class="t-en">Mamenchisaurus · Long-Neck Giant</span></div>
      <div class="t-hall">恐龙帝国展厅</div>
    </div>
    <div class="t-body">
      <div class="t-main">
        <div class="t-desc">超级长脖子巨龙！体长可达约 <strong>35 米</strong>（相当于 3 辆大公交车首尾相连），光脖子就占了全身一半长度，站在原地不动就能吃到高处嫩叶。</div>
        <div class="t-tip">English Tip: "It was a gentle <strong>herbivore</strong> (植食恐龙) with a super long neck!"</div>
        <div class="t-task">🎯 现场观察任务：站到它的大腿旁边比一比，你的身高大概到它的哪个位置？ &nbsp; 答：<span class="blank" style="min-width:26mm;"></span></div>
      </div>
      <div class="t-check">找到啦<br>✓ / 盖章</div>
    </div>
  </div>

  <div class="page-footer">
    <span>小小古生物学家探险手帐 · 中国古动物馆</span>
    <span>第 3 页 / 共 6 页 · 镇馆之宝寻宝（No.1 ~ No.4）</span>
  </div>
</section>

<!-- ==================== PAGE 4: 8件镇馆之宝寻宝（No.5 ~ No.8） ==================== -->
<section class="page">
  <div class="page-top">
    <div class="page-top-title">{SVG_FOSSIL} 镇馆之宝寻宝清单（下）· No.5 ~ No.8</div>
    <div class="page-top-tag">TREASURE HUNT 2/2</div>
  </div>

  <div class="treasure-card">
    <div class="treasure-top">
      <div><span class="t-badge">No.5</span><span class="t-name">五彩冠龙</span><span class="t-en">Guanlong · Ancestor of T-Rex</span></div>
      <div class="t-hall">恐龙帝国展厅</div>
    </div>
    <div class="t-body">
      <div class="t-main">
        <div class="t-desc">霸王龙家族的早期“老祖宗”！虽只有约 3 米长，却是最早的暴龙类成员之一。头顶长着一道非常精致的中空薄骨冠，像戴了一顶小皇冠。</div>
        <div class="t-tip">English Tip: "Guanlong means 'Crowned Dragon' — it wears a thin <strong>crown</strong> (皇冠)!"</div>
        <div class="t-task">🎯 现场观察任务：猜猜它头顶薄薄的“小皇冠”用来干嘛？（圈出答案） &nbsp; [ 打架顶撞 &nbsp;/&nbsp; 耍帅吸引伙伴 ]</div>
      </div>
      <div class="t-check">找到啦<br>✓ / 盖章</div>
    </div>
  </div>

  <div class="treasure-card">
    <div class="treasure-top">
      <div><span class="t-badge">No.6</span><span class="t-name">天山哈密翼龙蛋</span><span class="t-en">3D Pterosaur Eggs</span></div>
      <div class="t-hall">恐龙帝国展厅</div>
    </div>
    <div class="t-body">
      <div class="t-main">
        <div class="t-desc">世界极其罕见的 <strong>3D 立体保存</strong>翼龙蛋化石，科学家通过扫描还在里面看到了未出生的翼龙小宝宝！</div>
        <div class="t-tip">English Tip: "Fun fact: <strong>Pterosaurs</strong> (翼龙) are flying reptiles, NOT dinosaurs!"</div>
        <div class="t-task">🎯 现场观察任务：猜一猜，这些翼龙蛋是像鸡蛋的硬壳，还是像龟蛋的软壳？ &nbsp; 答：<span class="blank" style="min-width:22mm;"></span></div>
      </div>
      <div class="t-check">找到啦<br>✓ / 盖章</div>
    </div>
  </div>

  <div class="treasure-card">
    <div class="treasure-top">
      <div><span class="t-badge" style="background:#5B4B8A;">No.7</span><span class="t-name">埃氏马头骨</span><span class="t-en">Equus eisenmannae · Longest Horse Skull</span></div>
      <div class="t-hall">哺乳新生展厅</div>
    </div>
    <div class="t-body">
      <div class="t-main">
        <div class="t-desc"><strong>世界上已知个体最大、脸最长的马！</strong>光一个头骨长度就约 <strong>73 厘米</strong>，超长脸既方便嚼硬草，低头吃草时眼睛还能随时提防剑齿虎偷袭。</div>
        <div class="t-tip">English Tip: "Why the long face? This giant prehistoric horse had the biggest <strong>skull</strong> (头骨)!"</div>
        <div class="t-task">🎯 现场观察任务：隔空用手掌比一比，它的头骨大概有你几个手掌长？ &nbsp; 答：<span class="blank" style="min-width:14mm;"></span> 个手掌</div>
      </div>
      <div class="t-check">找到啦<br>✓ / 盖章</div>
    </div>
  </div>

  <div class="treasure-card">
    <div class="treasure-top">
      <div><span class="t-badge" style="background:#5B4B8A;">No.8</span><span class="t-name">猛犸象</span><span class="t-en">Mammoth · Ice Age Giant</span></div>
      <div class="t-hall">哺乳新生展厅</div>
    </div>
    <div class="t-body">
      <div class="t-main">
        <div class="t-desc">冰河时代巨无霸！浑身披着厚厚长毛和厚脂肪御寒，耳朵比现代非洲象小（防止冻伤），弯曲大长牙平均可达约 <strong>2.5 米</strong>长！</div>
        <div class="t-tip">English Tip: "Mammoths used their curved <strong>tusks</strong> (长牙) to clear snow and find grass!"</div>
        <div class="t-task">🎯 现场观察任务：猜一猜，它在冰天雪地里除了吓退天敌，大长牙还能干嘛？ &nbsp; 答：<span class="blank" style="min-width:26mm;"></span></div>
      </div>
      <div class="t-check">找到啦<br>✓ / 盖章</div>
    </div>
  </div>

  <div class="page-footer">
    <span>小小古生物学家探险手帐 · 中国古动物馆</span>
    <span>第 4 页 / 共 6 页 · 镇馆之宝寻宝（No.5 ~ No.8）</span>
  </div>
</section>

<!-- ==================== PAGE 5: 恐龙三大时期 + 冷知识 + 地球留言 + 5句口语 ==================== -->
<section class="page">
  <div class="page-top">
    <div class="page-top-title">{SVG_COMPASS} 恐龙时代速记 · 冷知识 · 逛馆英文口语</div>
    <div class="page-top-tag">FIELD KNOWLEDGE</div>
  </div>

  <div class="sec-title">三、恐龙三大时期时间轴（中生代）</div>
  <div class="era-grid">
    <div class="era-card">
      <div class="era-tag">约 2.5亿 ~ 2亿年前</div>
      <div class="era-name">三叠纪 Triassic</div>
      <div style="font-size:8.6pt;">恐龙刚刚诞生，早期个头还比较小；大灭绝幸存者<strong>水龙兽</strong>曾遍布远古超级大陆。</div>
    </div>
    <div class="era-card">
      <div class="era-tag jur">约 2亿 ~ 1.45亿年前</div>
      <div class="era-name">侏罗纪 Jurassic</div>
      <div style="font-size:8.6pt;">巨型恐龙的黄金时代！<strong>马门溪龙、董氏中华猛龙、五彩冠龙</strong>都生活在这个时期。</div>
    </div>
    <div class="era-card">
      <div class="era-tag cre">约 1.45亿 ~ 6600万年前</div>
      <div class="era-name">白垩纪 Cretaceous</div>
      <div style="font-size:8.6pt;">霸王龙、天山哈密翼龙闪亮登场，最后因小行星撞击地球画上了句号。</div>
    </div>
  </div>

  <div class="sec-title">四、冷知识彩蛋（Did You Know?）</div>
  <div class="fact-box">
    <div class="fact-item"><strong>1. 鸟类其实是活着的恐龙！</strong> <em>Birds are living dinosaurs!</em> 今天窗外的麻雀、小鸡都是恐龙演化留下的后代。</div>
    <div class="fact-item"><strong>2. 恐龙并不是全部住在同一个时代！</strong> 剑龙和霸王龙之间隔了 <strong>8000 多万年</strong>——比霸王龙离今天的人类还要遥远。</div>
    <div class="fact-item"><strong>3. 天上飞的、海里游的都不是恐龙！</strong> 翼龙和沧龙/鱼龙都是恐龙的爬行动物远房亲戚，真正的恐龙全都住在陆地上。</div>
  </div>

  <div class="sec-title">五、灭绝之殇 · 给地球写一句话</div>
  <div class="earth-msg">
    <div style="font-size:9pt; color:#1E3A2F; font-weight:700;">🌍 逛完「灭绝之殇展厅」，我想对地球和野生动物朋友们说：</div>
    <div class="write-line"></div>
    <div class="write-line"></div>
  </div>

  <div class="sec-title">六、逛馆必备 5 句英文口语（试着在展厅大声说出来！）</div>
  <div class="card-white" style="padding:2mm 3.5mm;">
    <div class="phrase-item"><div class="phrase-num">1</div><div><strong>Look at that huge skeleton!</strong> &nbsp;<span style="color:#6B7280;">（快看那具超大的骨架！）</span></div></div>
    <div class="phrase-item"><div class="phrase-num">2</div><div><strong>Was it a carnivore or a herbivore?</strong> &nbsp;<span style="color:#6B7280;">（它是肉食恐龙还是植食恐龙？）</span></div></div>
    <div class="phrase-item"><div class="phrase-num">3</div><div><strong>This fossil is millions of years old!</strong> &nbsp;<span style="color:#6B7280;">（这块化石有几千万岁啦！）</span></div></div>
    <div class="phrase-item"><div class="phrase-num">4</div><div><strong>Which dinosaur is your favorite?</strong> &nbsp;<span style="color:#6B7280;">（你最喜欢哪一种恐龙？）</span></div></div>
    <div class="phrase-item"><div class="phrase-num">5</div><div><strong>We should protect wild animals!</strong> &nbsp;<span style="color:#6B7280;">（我们要一起保护野生动物！）</span></div></div>
  </div>

  <div class="page-footer">
    <span>小小古生物学家探险手帐 · 中国古动物馆</span>
    <span>第 5 页 / 共 6 页 · 时代速记与英文口语</span>
  </div>
</section>

<!-- ==================== PAGE 6: 探险家大挑战 + 手绘笔记 + 通关认证 ==================== -->
<section class="page">
  <div class="page-top">
    <div class="page-top-title">{SVG_STAR} 探险家大挑战 · 手绘笔记 · 通关认证</div>
    <div class="page-top-tag">FINAL MISSION</div>
  </div>

  <div class="grid-2" style="margin-bottom:4mm;">
    <div class="card-white">
      <div style="font-weight:700; color:#1E3A2F; margin-bottom:2mm; font-size:9.5pt;">⚡ 挑战 1：英文单词连连看</div>
      <div class="match-grid">
        <div class="match-col">
          <div>1. Fossil &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;○</div>
          <div>2. Carnivore &nbsp;○</div>
          <div>3. Herbivore &nbsp;○</div>
          <div>4. Mammoth ○</div>
          <div>5. Skull &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;○</div>
          <div>6. Extinction ○</div>
        </div>
        <div class="match-col" style="font-size:8.2pt;">
          <div>○ A. 冰河时代的巨型长毛象</div>
          <div>○ B. 吃树叶和植物的恐龙</div>
          <div>○ C. 埋在地下变成石头的远古遗迹</div>
          <div>○ D. 牙齿锋利、专门吃肉的猎手</div>
          <div>○ E. 某种生物从地球上彻底消失</div>
          <div>○ F. 保护大脑的头部骨骼</div>
        </div>
      </div>
    </div>

    <div class="card-white">
      <div style="font-weight:700; color:#B85D19; margin-bottom:2mm; font-size:9.5pt;">🧠 挑战 2：真假大考验（画 √ 或 ×）</div>
      <ul class="tf-list">
        <li><span>1. 在天上飞的翼龙（Pterosaur）属于恐龙家族。</span><strong>（ &nbsp;&nbsp; ）</strong></li>
        <li><span>2. 五彩冠龙（Guanlong）是霸王龙家族早期祖先。</span><strong>（ &nbsp;&nbsp; ）</strong></li>
        <li><span>3. 鸟类（Birds）其实是恐龙演化留下的后代。</span><strong>（ &nbsp;&nbsp; ）</strong></li>
        <li><span>4. 水龙兽在多洲被发现，证明远古大陆曾连在一起。</span><strong>（ &nbsp;&nbsp; ）</strong></li>
      </ul>
      <div class="ans-key">家长参考答案：连线 1-C 2-D 3-B 4-A 5-F 6-E ｜ 判断 1.× 2.√ 3.√ 4.√</div>
    </div>
  </div>

  <div class="sec-title">🎨 探险家手绘笔记（画下你今天最喜欢的化石 / 古生物！）</div>
  <div class="sketch-box">
    <div style="font-size:8.5pt; color:#6B7280;">自由手绘区（也可以贴一张门票或印章哦！）</div>
    <div style="display:flex; gap:5mm; font-size:8.8pt; border-top:1px dashed #CBD5E1; padding-top:2.5mm;">
      <div>中文名：<span class="blank" style="min-width:26mm;"></span></div>
      <div>英文名：<span class="blank" style="min-width:28mm;"></span></div>
      <div style="flex:1;">最喜欢的原因：<span class="blank" style="min-width:42mm;"></span></div>
    </div>
  </div>

  <div class="cert-box">
    <div class="cert-title">🏆 小小古生物学家 · 通关认证 🏆</div>
    <div style="font-size:9.5pt; margin-bottom:3mm;">
      兹证明探险家 <span class="blank" style="min-width:28mm;"></span> 顺利完成 <strong>2027 元旦中国古动物馆（保定自然博物馆）</strong>科学寻宝之旅！
    </div>
    <div style="display:flex; justify-content:space-around; align-items:center; font-size:9.5pt;">
      <div>今日探险自评：<span style="font-size:13pt; letter-spacing:3px; color:#B85D19;">☆☆☆☆☆</span></div>
      <div>爸妈签名认证：<span class="blank" style="min-width:30mm;"></span></div>
    </div>
  </div>

  <div class="page-footer">
    <span>小小古生物学家探险手帐 · 中国古动物馆</span>
    <span>第 6 页 / 共 6 页 · 挑战与通关认证</span>
  </div>
</section>

</body>
</html>
"""

# =============================================================================
# 2. A4 4-UP -> CUT INTO 12x A6 (105 x 148 mm) CARDS FOR THE 3D-PRINTED A6 BINDER!
#    Top 14 mm kept clear with exact 19-38-19 mm punch alignment marks!
# =============================================================================
def a6_card(num, badge, title, body_html, accent="#1E3A2F"):
    return f"""
    <div class="a6-card">
      <div class="punch-bar">
        <span class="punch-dot" style="left:14.5mm;"></span>
        <span class="punch-dot" style="left:33.5mm;"></span>
        <span class="punch-dot center-ref" style="left:52.5mm;"></span>
        <span class="punch-dot" style="left:71.5mm;"></span>
        <span class="punch-dot" style="left:90.5mm;"></span>
      </div>
      <div class="a6-head" style="border-bottom-color:{accent};">
        <span class="a6-badge" style="background:{accent};">{badge}</span>
        <span class="a6-title">{title}</span>
      </div>
      <div class="a6-body">
        {body_html}
      </div>
      <div class="a6-foot">
        <span>2027 保定古动物馆 · A6 探险卡</span>
        <span>P.{num:02d}/12</span>
      </div>
    </div>
    """

A6_CARDS = [
    a6_card(1, "PASS", "探险家通行证", """
      <div style="background:#1E3A2F; color:#fff; border-radius:6px; padding:3mm 3.5mm; margin-bottom:3mm;">
        <div style="font-size:6.8pt; color:#F4C48E; font-weight:700;">JUNIOR PALEONTOLOGIST · 2027 元旦</div>
        <div style="font-family:'Noto Serif CJK SC',serif; font-size:11.5pt; font-weight:700; margin-top:1mm;">中国古动物馆<br>小小古生物学家探险本</div>
      </div>
      <div class="a6-field">探险家姓名：<span class="a6-line"></span></div>
      <div class="a6-field">探险日期：<span class="a6-line"></span></div>
      <div class="a6-field">同行伙伴：<span class="a6-line"></span></div>
      <div class="a6-note" style="margin-top:3mm;">📌 <strong>文明提示</strong>：拍照不开闪光灯，不触摸珍贵真化石哦！</div>
      <div style="margin-top:3.5mm; border:1.2px dashed #B85D19; border-radius:6px; padding:2.5mm; text-align:center; font-size:7.5pt; color:#B85D19;">
        本页可贴博物馆门票 / 纪念章
      </div>
    """, "#1E3A2F"),

    a6_card(2, "MAP", "五大常设展厅打卡", """
      <div class="a6-hall"><span class="a6-chk">☐</span><div><strong>1. 地球脉动</strong>：矿石、陨石、大陆漂移铁证<strong>水龙兽</strong></div></div>
      <div class="a6-hall"><span class="a6-chk">☐</span><div><strong>2. 远古海洋</strong>：生命登陆，“地球第一张脸”<strong>奇迹秀山鱼</strong></div></div>
      <div class="a6-hall"><span class="a6-chk">☐</span><div><strong>3. 恐龙帝国</strong>：<strong>马门溪龙、董氏中华猛龙、五彩冠龙、翼龙蛋</strong></div></div>
      <div class="a6-hall"><span class="a6-chk">☐</span><div><strong>4. 哺乳新生</strong>：冰河时代<strong>猛犸象</strong>与最长脸<strong>埃氏马</strong></div></div>
      <div class="a6-hall"><span class="a6-chk">☐</span><div><strong>5. 灭绝之殇</strong>：认识生物大灭绝，学会守护野生动物</div></div>
      <div class="a6-note" style="margin-top:2.5mm;">🚗 行程速记：Day1 总督署+古莲花池+西大街 ｜ Day2 淮军公所+古动物馆→返京</div>
    """, "#2C6E75"),

    a6_card(3, "WORDS", "12 个古生物英文词卡", """
      <div class="a6-vgrid">
        <div><strong>Fossil</strong> 化石</div><div><strong>Skeleton</strong> 骨架</div>
        <div><strong>Dinosaur</strong> 恐龙</div><div><strong>Carnivore</strong> 肉食</div>
        <div><strong>Herbivore</strong> 植食</div><div><strong>Evolution</strong> 演化</div>
        <div><strong>Extinction</strong> 灭绝</div><div><strong>Mammoth</strong> 猛犸象</div>
        <div><strong>Skull</strong> 头骨</div><div><strong>Meteorite</strong> 陨石</div>
        <div><strong>Ice Age</strong> 冰河时代</div><div><strong>Paleontologist</strong> 古生物学家</div>
      </div>
      <div style="margin-top:3mm; font-size:7.6pt; font-weight:700; color:#1E3A2F;">🗣️ 逛馆必备 5 句英文：</div>
      <ul class="a6-ul">
        <li>Look at that huge skeleton!</li>
        <li>Was it a carnivore or a herbivore?</li>
        <li>This fossil is millions of years old!</li>
        <li>Which dinosaur is your favorite?</li>
        <li>We should protect wild animals!</li>
      </ul>
    """, "#1E3A2F"),

    a6_card(4, "No.1 & 2", "水龙兽 & 奇迹秀山鱼", """
      <div class="a6-tbox">
        <div class="a6-tt">☐ No.1 水龙兽 <span>Lystrosaurus · 地球脉动</span></div>
        <div class="a6-td">2.5亿年前大灭绝幸存者，在中国、非洲、南极均有发现，证明<strong>远古大陆曾连在一起</strong>。</div>
        <div class="a6-tq">🎯 嘴巴前端有几颗往下长的小獠牙？答：<span class="a6-sline"></span> 颗</div>
      </div>
      <div class="a6-tbox">
        <div class="a6-tt">☐ No.2 奇迹秀山鱼 <span>Miraculous Fish · 远古海洋</span></div>
        <div class="a6-td">4.36亿年前最早头尾完整有颌鱼类，“地球第一张脸”，全长仅约 <strong>3 厘米</strong>！</div>
        <div class="a6-tq">🎯 它和你的大拇指比，谁更长？答：<span class="a6-sline" style="min-width:18mm;"></span></div>
      </div>
    """, "#2C6E75"),

    a6_card(5, "No.3 ★", "董氏中华猛龙（头号宝藏）", """
      <div class="a6-tbox" style="border-color:#B85D19; background:#FFFBF5;">
        <div class="a6-tt" style="color:#9A3412;">☐ 董氏中华猛龙 <span>Sinraptor dongi · 恐龙帝国</span></div>
        <div class="a6-td"><strong>全世界唯一接近完整保存的中华猛龙骨骼化石！</strong>体长约 7.6 米、身高近 3 米，是 1.6 亿年前侏罗纪奔跑极快的顶级肉食霸主。</div>
        <div class="a6-en">Tip: "Sinraptor was a fast <strong>carnivore</strong> with razor-sharp teeth!"</div>
        <div class="a6-tq">🎯 观察它的前爪和强壮后腿，它是靠两脚跑还是四脚跑？<br>答：<span class="a6-sline" style="min-width:30mm;"></span></div>
      </div>
      <div class="a6-stamp-row"><span>头号镇馆之宝打卡盖章区</span></div>
    """, "#B85D19"),

    a6_card(6, "No.4 & 5", "马门溪龙 & 五彩冠龙", """
      <div class="a6-tbox">
        <div class="a6-tt">☐ No.4 马门溪龙 <span>Mamenchisaurus · 恐龙帝国</span></div>
        <div class="a6-td">体长可达 <strong>35 米</strong>（3 辆公交车长），光脖子就占一半！温和的植食巨龙。</div>
        <div class="a6-tq">🎯 站大腿旁比一比，你到它哪儿？答：<span class="a6-sline" style="min-width:18mm;"></span></div>
      </div>
      <div class="a6-tbox">
        <div class="a6-tt">☐ No.5 五彩冠龙 <span>Guanlong · 恐龙帝国</span></div>
        <div class="a6-td">霸王龙早期老祖宗，体长约 3 米，头顶有一道精致中空薄骨冠。</div>
        <div class="a6-tq">🎯 小皇冠用来干嘛？（打架顶撞 / 耍帅吸引伙伴）</div>
      </div>
    """, "#B85D19"),

    a6_card(7, "No.6 & 7", "哈密翼龙蛋 & 埃氏马", """
      <div class="a6-tbox">
        <div class="a6-tt">☐ No.6 天山哈密翼龙蛋 <span>3D Pterosaur Eggs</span></div>
        <div class="a6-td">罕见 <strong>3D 立体保存</strong>翼龙蛋，扫描可见胚胎！<em>翼龙是飞行爬行动物，不是恐龙。</em></div>
        <div class="a6-tq">🎯 猜猜是硬壳还是像龟蛋的软壳？答：<span class="a6-sline" style="min-width:16mm;"></span></div>
      </div>
      <div class="a6-tbox">
        <div class="a6-tt">☐ No.7 埃氏马头骨 <span>Equus eisenmannae</span></div>
        <div class="a6-td">已知最大、脸最长的马！光头骨长约 <strong>73 厘米</strong>，低头吃草也能提防剑齿虎。</div>
        <div class="a6-tq">🎯 头骨大概有你几个手掌长？答：<span class="a6-sline"></span> 个</div>
      </div>
    """, "#5B4B8A"),

    a6_card(8, "No.8", "冰河巨兽 · 猛犸象", """
      <div class="a6-tbox">
        <div class="a6-tt" style="color:#5B4B8A;">☐ 猛犸象 <span>Mammoth · 哺乳新生展厅</span></div>
        <div class="a6-td">冰河时代巨无霸！披厚毛与脂肪御寒，耳朵比非洲象小（防冻伤），弯曲大长牙平均约 <strong>2.5 米</strong>长！</div>
        <div class="a6-en">Tip: "Mammoths used their curved <strong>tusks</strong> to clear snow!"</div>
        <div class="a6-tq">🎯 在冰天雪地里，大长牙除了吓退天敌还能干嘛？<br>答：<span class="a6-sline" style="min-width:45mm;"></span></div>
      </div>
      <div class="a6-stamp-row"><span>猛犸象打卡盖章区</span></div>
    """, "#5B4B8A"),

    a6_card(9, "ERA", "恐龙三大时期 & 冷知识", """
      <div class="a6-era"><strong>三叠纪</strong> (2.5亿~2亿)：恐龙初生；水龙兽遍布大地。</div>
      <div class="a6-era"><strong>侏罗纪</strong> (2亿~1.45亿)：巨龙黄金时代（马门溪龙、中华猛龙、五彩冠龙）。</div>
      <div class="a6-era"><strong>白垩纪</strong> (1.45亿~6600万)：霸王龙、哈密翼龙，小行星撞击落幕。</div>
      <div style="font-size:7.6pt; font-weight:700; color:#B85D19; margin:2mm 0 1mm;">💡 冷知识（Did You Know?）：</div>
      <ul class="a6-ul">
        <li><strong>鸟类是活着的恐龙！</strong>麻雀、小鸡都是恐龙后代。</li>
        <li>剑龙和霸王龙隔了 <strong>8000多万年</strong>，比霸王龙离我们还远。</li>
        <li>翼龙和沧龙/鱼龙都不是恐龙，真恐龙全住陆地上！</li>
      </ul>
    """, "#1E3A2F"),

    a6_card(10, "QUIZ", "探险家大挑战", """
      <div style="font-size:7.5pt; font-weight:700; color:#1E3A2F; margin-bottom:1mm;">⚡ 连连看（把字母填在括号里）：</div>
      <div class="a6-quiz">
        <div>1. Fossil ( &nbsp; ) &nbsp; 2. Carnivore ( &nbsp; ) &nbsp; 3. Herbivore ( &nbsp; )</div>
        <div>4. Mammoth ( &nbsp; ) &nbsp; 5. Skull ( &nbsp; ) &nbsp; 6. Extinction ( &nbsp; )</div>
        <div style="font-size:6.8pt; color:#4B5563; margin-top:1mm;">A.长毛猛犸象 B.植食恐龙 C.石头化石 D.肉食猎手 E.彻底灭绝 F.头部骨骼</div>
      </div>
      <div style="font-size:7.5pt; font-weight:700; color:#B85D19; margin:2.5mm 0 1mm;">🧠 真假判断（√ 或 ×）：</div>
      <div class="a6-quiz">
        <div>1. 天上飞的翼龙属于恐龙家族。（ &nbsp; ）</div>
        <div>2. 五彩冠龙是霸王龙早期祖先。（ &nbsp; ）</div>
        <div>3. 鸟类其实是恐龙演化留下的后代。（ &nbsp; ）</div>
        <div>4. 水龙兽证明远古大陆曾连在一起。（ &nbsp; ）</div>
      </div>
      <div style="font-size:6.2pt; color:#9CA3AF; text-align:right; margin-top:2mm; transform:rotate(180deg);">
        答案：1C 2D 3B 4A 5F 6E ｜ 1× 2√ 3√ 4√
      </div>
    """, "#B85D19"),

    a6_card(11, "DRAW", "手绘化石笔记", """
      <div style="font-size:7.5pt; color:#4B5563; margin-bottom:1.5mm;">画下今天你最喜欢的化石或恐龙：</div>
      <div style="border:1.3px dashed #1E3A2F; border-radius:6px; height:64mm; background:#FCFBFA; margin-bottom:2.5mm;"></div>
      <div class="a6-field">中文/英文名：<span class="a6-line"></span></div>
      <div class="a6-field">最喜欢的原因：<span class="a6-line"></span></div>
    """, "#2C6E75"),

    a6_card(12, "AWARD", "地球留言 & 通关认证", """
      <div style="font-size:7.5pt; font-weight:700; color:#2C6E75;">🌍 逛完灭绝之殇，给地球写一句话：</div>
      <div style="border-bottom:1px dashed #64748B; height:7.5mm;"></div>
      <div style="border-bottom:1px dashed #64748B; height:7.5mm; margin-bottom:4mm;"></div>
      <div style="border:2px double #B85D19; border-radius:8px; padding:3.5mm; background:#FFFBF4; text-align:center;">
        <div style="font-family:'Noto Serif CJK SC',serif; font-size:10.5pt; font-weight:700; color:#B85D19; margin-bottom:2mm;">🏆 小小古生物学家通关认证 🏆</div>
        <div style="font-size:8pt; line-height:1.6;">
          兹证明探险家 <span class="a6-sline" style="min-width:18mm;"></span><br>
          完成中国古动物馆科学寻宝之旅！
        </div>
        <div style="margin-top:2.5mm; font-size:11pt; letter-spacing:3px; color:#B85D19;">☆☆☆☆☆</div>
        <div style="margin-top:2.5mm; font-size:7.8pt;">爸妈签字：<span class="a6-sline" style="min-width:22mm;"></span></div>
      </div>
    """, "#B85D19"),
]

A4_TO_A6_SHEETS = ""
for sheet_idx in range(0, len(A6_CARDS), 4):
    chunk = "".join(A6_CARDS[sheet_idx:sheet_idx + 4])
    A4_TO_A6_SHEETS += f'<section class="a4-sheet">{chunk}</section>\n'

A6_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>2027 中国古动物馆 A6 活页探险卡（A4 四拼一裁切版）</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }}
  body {{
    font-family: "Noto Sans CJK SC", "WenQuanYi Zen Hei", sans-serif;
    color: #1F2933;
    background: #FFFFFF;
  }}
  .a4-sheet {{
    width: 210mm;
    height: 297mm;
    display: grid;
    grid-template-columns: 105mm 105mm;
    grid-template-rows: 148.5mm 148.5mm;
    page-break-after: always;
    overflow: hidden;
  }}
  .a4-sheet:last-child {{ page-break-after: auto; }}
  .a6-card {{
    width: 105mm;
    height: 148.5mm;
    border: 0.35pt dashed #CBD5E1;
    padding: 15mm 6mm 5.5mm 6mm; /* Top 15mm clear for 3D-printed A6 short-edge rings! */
    position: relative;
    overflow: hidden;
    display: flex;
    flex-direction: column;
  }}
  /* Exact 19-38-19 mm punch alignment dots at y = 7 mm from top edge! */
  .punch-bar {{
    position: absolute;
    top: 0;
    left: 0;
    width: 105mm;
    height: 14mm;
    pointer-events: none;
  }}
  .punch-dot {{
    position: absolute;
    top: 7mm;
    width: 5.5mm;
    height: 5.5mm;
    transform: translate(-50%, -50%);
    border: 0.5pt dotted #CBD5E1;
    border-radius: 50%;
  }}
  .punch-dot.center-ref {{
    width: 2.2mm;
    height: 2.2mm;
    border-style: solid;
    border-color: #E2E8F0;
  }}
  .a6-head {{
    display: flex;
    align-items: center;
    gap: 2mm;
    border-bottom: 1.4px solid #1E3A2F;
    padding-bottom: 1.8mm;
    margin-bottom: 2.8mm;
  }}
  .a6-badge {{
    color: #fff;
    font-size: 7pt;
    font-weight: 700;
    padding: 0.5mm 2mm;
    border-radius: 3px;
  }}
  .a6-title {{
    font-family: "Noto Serif CJK SC", serif;
    font-size: 10pt;
    font-weight: 700;
    color: #1E3A2F;
  }}
  .a6-body {{
    flex: 1;
    font-size: 7.8pt;
    line-height: 1.42;
  }}
  .a6-foot {{
    display: flex;
    justify-content: space-between;
    font-size: 6.5pt;
    color: #9CA3AF;
    border-top: 0.6px dashed #E5E7EB;
    padding-top: 1.5mm;
  }}
  .a6-field {{
    margin-bottom: 2.5mm;
    font-size: 8.2pt;
  }}
  .a6-line {{
    display: inline-block;
    border-bottom: 1px solid #4B5563;
    min-width: 56mm;
    height: 4mm;
  }}
  .a6-sline {{
    display: inline-block;
    border-bottom: 1px solid #4B5563;
    min-width: 10mm;
    height: 3.5mm;
  }}
  .a6-note {{
    background: #EEF6F7;
    color: #2C6E75;
    padding: 1.8mm 2.5mm;
    border-radius: 4px;
    font-size: 7.2pt;
  }}
  .a6-hall {{
    display: flex;
    gap: 2mm;
    align-items: flex-start;
    padding: 1.8mm 2mm;
    border: 0.8px solid #E5E7EB;
    border-radius: 5px;
    margin-bottom: 1.8mm;
    font-size: 7.6pt;
  }}
  .a6-chk {{
    font-size: 10pt;
    color: #B85D19;
    line-height: 1.1;
  }}
  .a6-vgrid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.4mm;
    font-size: 7.4pt;
  }}
  .a6-vgrid div {{
    background: #F8F6F0;
    border: 0.7px solid #DDD6C5;
    border-radius: 4px;
    padding: 1mm 1.8mm;
  }}
  .a6-ul {{
    padding-left: 3.5mm;
    font-size: 7.2pt;
    line-height: 1.45;
  }}
  .a6-tbox {{
    border: 1px solid #D1D5DB;
    border-radius: 6px;
    padding: 2.4mm 2.8mm;
    margin-bottom: 2.5mm;
    background: #FFFFFF;
  }}
  .a6-tt {{
    font-weight: 700;
    font-size: 8.6pt;
    color: #1E3A2F;
    margin-bottom: 1mm;
  }}
  .a6-tt span {{
    font-size: 6.8pt;
    color: #6B7280;
    font-weight: 400;
    margin-left: 2px;
  }}
  .a6-td {{
    font-size: 7.4pt;
    margin-bottom: 1.5mm;
  }}
  .a6-en {{
    font-size: 7pt;
    color: #2C6E75;
    background: #EEF6F7;
    padding: 1mm 2mm;
    border-radius: 3px;
    margin-bottom: 1.5mm;
  }}
  .a6-tq {{
    font-size: 7.5pt;
    font-weight: 700;
    color: #9A3412;
    background: #FFF7ED;
    border: 0.8px dashed #FDBA74;
    padding: 1.4mm 2mm;
    border-radius: 4px;
  }}
  .a6-stamp-row {{
    border: 1.2px dashed #CBD5E1;
    border-radius: 6px;
    height: 28mm;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #9CA3AF;
    font-size: 7.5pt;
  }}
  .a6-era {{
    background: #F8F6F0;
    border-left: 2.5px solid #1E3A2F;
    padding: 1.4mm 2.2mm;
    margin-bottom: 1.6mm;
    font-size: 7.4pt;
  }}
  .a6-quiz {{
    background: #FBF9F4;
    border: 0.8px solid #DDD6C5;
    border-radius: 5px;
    padding: 2mm 2.4mm;
    font-size: 7.3pt;
    line-height: 1.55;
  }}
</style>
</head>
<body>
{A4_TO_A6_SHEETS}
</body>
</html>
"""

a4_html_path = os.path.join(OUT_DIR, "baoding_2027_A4_handbook.html")
a4_pdf_path = os.path.join(OUT_DIR, "baoding_2027_A4_handbook.pdf")
a6_html_path = os.path.join(OUT_DIR, "baoding_2027_A4_to_A6_binder.html")
a6_pdf_path = os.path.join(OUT_DIR, "baoding_2027_A4_to_A6_binder.pdf")

with open(a4_html_path, "w", encoding="utf-8") as f:
    f.write(A4_HTML)
with open(a6_html_path, "w", encoding="utf-8") as f:
    f.write(A6_HTML)

def render_pdf(html_path, pdf_path):
    cmd = [
        "chromium-browser",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--print-to-pdf-no-header",
        f"--print-to-pdf={pdf_path}",
        f"file://{html_path}",
    ]
    subprocess.run(cmd, check=True)
    print("Generated:", pdf_path, os.path.getsize(pdf_path), "bytes")

render_pdf(a4_html_path, a4_pdf_path)
render_pdf(a6_html_path, a6_pdf_path)
