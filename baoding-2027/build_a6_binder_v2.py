"""
V3 Upgraded A4 4-up -> 24x A6 (105 x 148.5 mm) Explorer Binder Cards (6 sheets of A4)
Includes:
  - Full Baoding 2-day itinerary (09:30 departure, Maxx by Steigenberger Shenzhen Park Hotel, Option B)
  - 4 NEW Baoding Historic Scenic Spot Check-in & Tracing Cards (P05-P08) with faint hand-drawn SVG
    line-art backgrounds so kids can trace/draw or write right over them:
      * 直隶总督署 (Qing Dynasty Governor's Office & Memorial Arch)
      * 古莲花池   (Ancient Lotus Pond Arch Bridge, Pavilion & Lotus)
      * 保定西大街 (West Street Lanterns & Baoding Donkey Burger)
      * 淮军公所   (Huai Army Guild Hall Huizhou Horse-Head Wall & Grand Opera Stage)
  - Complete Paleozoological Museum Explorer Guide (5 halls, 12 vocab cards, 8 individual treasure
    collector cards, 3 eras, fun facts, 5 phrases, quiz, traceable fossil sketchbook, certificate)

Fits the 3D-printed A6 Short-Edge Binder:
  - Top 15.5 mm clear binding zone
  - Exact 19-38-19 mm punch alignment circles at x = 14.5, 33.5, 71.5, 90.5 mm (y = 7.0 mm)
  - Center alignment dot at x = 52.5 mm
"""

import os
import subprocess

OUT_DIR = "/mnt/storage01/alonzo/bvac/baoding_2027"
os.makedirs(OUT_DIR, exist_ok=True)

TOTAL_PAGES = 28

# =============================================================================
# FAINT HAND-DRAWN SVG LINE-ART ILLUSTRATIONS (designed for tracing & writing over!)
# Stroke uses soft slate-sepia (#8A94A0) at low opacity so it prints cleanly in color & B&W
# =============================================================================
SVG_ZONGDU = """
<svg viewBox="0 0 280 200" width="100%" height="100%" fill="none" stroke="#64748B" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
  <!-- Main Qing Hall upturned roof -->
  <path d="M22 86 Q60 72 95 44 L185 44 Q220 72 258 86" stroke-width="2.2"/>
  <path d="M36 92 L244 92"/>
  <path d="M72 44 Q140 34 208 44"/>
  <!-- Roof ridge ornaments -->
  <path d="M92 44 L88 34 L98 38 M188 44 L192 34 L182 38"/>
  <!-- Pillars & Grand Hall doors -->
  <line x1="56" y1="92" x2="56" y2="162" stroke-width="2"/>
  <line x1="94" y1="92" x2="94" y2="162" stroke-width="2"/>
  <line x1="186" y1="92" x2="186" y2="162" stroke-width="2"/>
  <line x1="224" y1="92" x2="224" y2="162" stroke-width="2"/>
  <!-- Center Plaque (直隶总督部院) -->
  <rect x="114" y="96" width="52" height="18" rx="2"/>
  <line x1="122" y1="105" x2="158" y2="105" stroke-dasharray="3 3"/>
  <!-- Stone Steps & Base -->
  <line x1="34" y1="162" x2="246" y2="162" stroke-width="2"/>
  <line x1="106" y1="162" x2="106" y2="182"/>
  <line x1="174" y1="162" x2="174" y2="182"/>
  <line x1="106" y1="169" x2="174" y2="169"/>
  <line x1="106" y1="176" x2="174" y2="176"/>
  <line x1="20" y1="182" x2="260" y2="182" stroke-dasharray="6 4"/>
  <!-- Hanging Lanterns -->
  <ellipse cx="75" cy="112" rx="7" ry="10"/>
  <line x1="75" y1="92" x2="75" y2="102"/>
  <line x1="75" y1="122" x2="75" y2="130"/>
  <ellipse cx="205" cy="112" rx="7" ry="10"/>
  <line x1="205" y1="92" x2="205" y2="102"/>
  <line x1="205" y1="122" x2="205" y2="130"/>
  <!-- Cloud wisps -->
  <path d="M26 36 Q34 28 46 32 Q54 26 64 34" stroke-dasharray="4 3"/>
  <path d="M214 30 Q224 22 236 28 Q246 24 256 32" stroke-dasharray="4 3"/>
</svg>
"""

SVG_LIANCHI = """
<svg viewBox="0 0 280 200" width="100%" height="100%" fill="none" stroke="#64748B" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
  <!-- Classical Hexagonal Garden Pavilion (left) -->
  <path d="M36 68 Q62 56 80 34 Q98 56 124 68" stroke-width="2"/>
  <path d="M46 74 L114 74"/>
  <circle cx="80" cy="30" r="3.5"/>
  <line x1="56" y1="74" x2="56" y2="122" stroke-width="1.8"/>
  <line x1="104" y1="74" x2="104" y2="122" stroke-width="1.8"/>
  <path d="M48 122 L112 122"/>
  <!-- Stone Arch Bridge (right) -->
  <path d="M126 146 Q188 100 250 146" stroke-width="2.2"/>
  <path d="M142 146 Q188 116 234 146" stroke-width="1.6"/>
  <path d="M132 135 Q188 90 244 135" stroke-dasharray="4 3"/>
  <!-- Water Ripples -->
  <path d="M22 156 Q48 150 74 156 T126 156 T178 156 T230 156 T264 156"/>
  <path d="M40 172 Q66 166 92 172 T144 172 T196 172 T248 172" stroke-dasharray="5 4"/>
  <!-- Lotus Flower & Leaf (foreground) -->
  <ellipse cx="66" cy="166" rx="22" ry="8"/>
  <path d="M66 166 L82 162"/>
  <path d="M206 166 Q196 150 206 138 Q216 150 206 166 Z"/>
  <path d="M206 166 Q188 156 192 144 Q202 150 206 166"/>
  <path d="M206 166 Q224 156 220 144 Q210 150 206 166"/>
  <!-- Willow branches top right -->
  <path d="M254 16 Q236 44 232 76 M264 20 Q250 50 248 84 M242 14 Q222 38 218 66" stroke-dasharray="3 3"/>
</svg>
"""

SVG_XIDAJIE = """
<svg viewBox="0 0 280 200" width="100%" height="100%" fill="none" stroke="#64748B" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
  <!-- Daci Pavilion (大慈阁 3-tier upturned eaves tower) center-left -->
  <path d="M56 36 Q78 24 100 36" stroke-width="1.8"/>
  <circle cx="78" cy="20" r="2.5"/>
  <path d="M46 60 Q78 48 110 60" stroke-width="1.9"/>
  <line x1="60" y1="36" x2="60" y2="54"/><line x1="96" y1="36" x2="96" y2="54"/>
  <path d="M36 88 Q78 74 120 88" stroke-width="2.1"/>
  <line x1="54" y1="60" x2="54" y2="82"/><line x1="102" y1="60" x2="102" y2="82"/>
  <line x1="48" y1="88" x2="48" y2="174" stroke-width="2"/>
  <line x1="108" y1="88" x2="108" y2="174" stroke-width="2"/>
  <rect x="66" y="138" width="24" height="36" rx="10"/>

  <!-- Festive String of West Street Lanterns (right) -->
  <path d="M126 38 Q196 64 264 36" stroke-width="1.5"/>
  <line x1="154" y1="47" x2="154" y2="58"/><ellipse cx="154" cy="70" rx="10" ry="13"/><line x1="154" y1="83" x2="154" y2="92"/>
  <line x1="196" y1="53" x2="196" y2="64"/><ellipse cx="196" cy="78" rx="12" ry="15"/><line x1="196" y1="93" x2="196" y2="104"/>
  <line x1="238" y1="45" x2="238" y2="56"/><ellipse cx="238" cy="68" rx="10" ry="13"/><line x1="238" y1="81" x2="238" y2="90"/>

  <!-- Cute Round Crispy Baoding Donkey Burger (驴火) bottom-right -->
  <ellipse cx="196" cy="150" rx="34" ry="15" stroke-width="2"/>
  <path d="M164 152 Q196 163 228 152" stroke-dasharray="3 3"/>
  <path d="M172 144 Q196 138 220 144"/>
  <path d="M184 128 Q180 120 186 114 M196 126 Q192 118 198 112 M208 128 Q204 120 210 114"/>
  <line x1="16" y1="176" x2="264" y2="176" stroke-dasharray="6 4"/>
</svg>
"""

SVG_HUAIJUN = """
<svg viewBox="0 0 280 200" width="100%" height="100%" fill="none" stroke="#64748B" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
  <!-- Classic Huizhou Stepped Horse-Head Walls (徽派马头墙) left & right -->
  <path d="M18 176 L18 106 L34 106 L34 86 L52 86 L52 66 L72 66 L72 176" stroke-width="2"/>
  <line x1="14" y1="106" x2="36" y2="106" stroke-width="2.4"/>
  <line x1="30" y1="86" x2="54" y2="86" stroke-width="2.4"/>
  <line x1="48" y1="66" x2="74" y2="66" stroke-width="2.4"/>

  <path d="M262 176 L262 106 L246 106 L246 86 L228 86 L228 66 L208 66 L208 176" stroke-width="2"/>
  <line x1="244" y1="106" x2="266" y2="106" stroke-width="2.4"/>
  <line x1="226" y1="86" x2="250" y2="86" stroke-width="2.4"/>
  <line x1="206" y1="66" x2="232" y2="66" stroke-width="2.4"/>

  <!-- Grand Indoor Qing Opera Stage (大戏楼) center -->
  <path d="M76 84 Q108 72 140 48 Q172 72 204 84" stroke-width="2.2"/>
  <path d="M84 90 L196 90"/>
  <line x1="94" y1="90" x2="94" y2="152" stroke-width="2"/>
  <line x1="186" y1="90" x2="186" y2="152" stroke-width="2"/>
  <!-- Stage Curtains & Platform -->
  <path d="M94 96 Q116 112 140 96 Q164 112 186 96" stroke-dasharray="4 3"/>
  <rect x="82" y="152" width="116" height="24" rx="2" stroke-width="1.8"/>
  <line x1="82" y1="160" x2="198" y2="160"/>
  <line x1="14" y1="176" x2="266" y2="176" stroke-dasharray="6 4"/>
</svg>
"""

SVG_DINO_TRACE = """
<svg viewBox="0 0 280 220" width="100%" height="100%" fill="none" stroke="#64748B" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
  <!-- Cute friendly long-neck Mamenchisaurus outline for tracing -->
  <path d="M42 174 Q66 170 92 152 Q112 132 144 134 Q172 136 186 122 Q200 100 214 66 Q220 50 232 48 Q246 48 248 56 Q246 64 232 64 Q222 66 216 84 Q206 116 196 138 Q194 152 192 184 L178 184 L176 156 Q152 162 128 158 L124 184 L110 184 L110 156 Q82 172 42 174 Z" stroke-dasharray="5 3"/>
  <circle cx="236" cy="54" r="2"/>
  <!-- Spiral Ammonite Fossil (bottom-left corner) -->
  <path d="M46 62 c0-7 6-12 13-12 9 0 15 8 15 17 0 13-11 23-24 23-17 0-30-14-30-31 0-21 16-36 37-36 20 0 34 15 34 34" stroke-dasharray="4 3"/>
  <!-- Dino footprint -->
  <path d="M226 168 L220 156 M232 166 L232 152 M238 168 L244 156 M224 176 Q232 184 240 176" stroke-dasharray="3 2"/>
</svg>
"""


def a6_card(num, badge, title, body_html, accent="#1E3A2F", section_label="2027 保定探险手帐"):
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
        <span>{section_label}</span>
        <span>P.{num:02d} / {TOTAL_PAGES}</span>
      </div>
    </div>
    """


def scenic_checkin_card(num, badge, title, subtitle, fact, mission, svg_bg, accent="#2C6E75"):
    body = f"""
      <div class="sc-sub">{subtitle}</div>
      <div class="sc-fact">{fact}</div>
      <div class="sc-canvas">
        <div class="sc-bg">{svg_bg}</div>
        <div class="sc-canvas-label">✏️ 淡色手绘底图 · 可以照着描红涂色，或直接写下你的发现！</div>
        <div class="sc-stamp">景点打卡<br>✓ / 盖章</div>
      </div>
      <div class="sc-mission">{mission}</div>
    """
    return a6_card(num, badge, title, body, accent=accent, section_label="保定景点打卡 · 手绘写字卡")


def treasure_card(num, no_str, cn_name, en_name, hall, desc, en_tip, task_html, accent="#B85D19", star=False):
    star_style = "border:1.6px solid #B85D19; background:#FFFBF4;" if star else ""
    badge = f"{no_str} ★" if star else no_str
    body = f"""
      <div class="t-meta-row">
        <span class="t-en">{en_name}</span>
        <span class="t-hall">{hall}</span>
      </div>
      <div class="t-card-main" style="{star_style}">
        <div class="t-desc">{desc}</div>
        <div class="t-tip"><strong>English Tip:</strong> {en_tip}</div>
      </div>
      <div class="t-task">
        {task_html}
      </div>
      <div class="t-bottom-stamp">
        <div class="t-stamp-box">
          <span>打卡 / 盖章 / ✓</span>
        </div>
      </div>
    """
    return a6_card(num, badge, cn_name, body, accent=accent, section_label="镇馆之宝寻宝卡")


CARDS = [
    # ==================== SHEET 1 (P01-P04): 封面 + 行前 + 两日行程 ====================
    a6_card(1, "PASS", "探险家通行证", """
      <div class="hero-card">
        <div class="hero-sub">2027 NEW YEAR · BAODING TRIP</div>
        <div class="hero-title">保定亲子自驾<br>&amp; 中国古动物馆探险本</div>
        <div class="hero-chips">
          <span>两大一小（9岁）</span>
          <span>2天1晚</span>
          <span>北京 ↔ G4 ↔ 保定</span>
        </div>
      </div>
      <div class="field-row">探险家姓名：<span class="line-fill"></span></div>
      <div class="field-row">出发日期：<span class="line-fill"></span></div>
      <div class="field-row">同行伙伴：<span class="line-fill"></span></div>
      <div class="polite-box">📌 文明提示：拍照不开闪光灯，不触摸珍贵真化石哦！</div>
    """, "#1E3A2F", "Explorer Pass"),

    a6_card(2, "PREP", "行前准备 & 预算速查", """
      <div class="prep-item"><span>☐</span><div><strong>实名预约：</strong>微信公众号「中国古动物馆保定自然博物馆」（成人40元，9岁娃优待也需预约），优选 <strong>Day 2 下午场</strong>。</div></div>
      <div class="prep-item"><span>☐</span><div><strong>证件物品：</strong>大人身份证 + 孩子身份证/户口本照片；保温杯、小零食、笔（馆内可存包、有直饮水）。</div></div>
      <div class="prep-item"><span>☐</span><div><strong>洋葱穿衣：</strong>保暖内搭 + 卫衣/毛衣 + 羽绒服，进暖气馆方便脱外套。</div></div>
      <div class="prep-item"><span>☐</span><div><strong>已订酒店：</strong><strong>保定深圳园美仑美奂酒店</strong>（创智路199号，紧邻古动物馆与G4高速口，距老城约20~25分钟车程）。</div></div>
      <div class="budget-card">
        <div style="font-weight:700; color:#B85D19; margin-bottom:1mm;">💰 参考预算（一家三口）</div>
        <div>油费过路 260 ｜ 酒店 300~450 ｜ 门票 250~300 ｜ 餐饮 450</div>
        <div style="font-weight:700; color:#1E3A2F; margin-top:1mm;">合计约：1300 ~ 1500 元</div>
      </div>
    """, "#2C6E75", "家长速查 · 行前"),

    a6_card(3, "DAY 1", "官署 + 大慈阁 + 西大街", """
      <div class="tl-row"><span class="tl-t">09:30</span><div>☐ <strong>北京出发</strong>：G4 京港澳高速直达保定（1.5~2h）。</div></div>
      <div class="tl-row"><span class="tl-t">11:30</span><div>☐ <strong>保定驴火（或先放行李）</strong>：闫家/永茂/三春驴肉火烧；备选白运章包子。</div></div>
      <div class="tl-row"><span class="tl-t">13:30</span><div>☐ <strong>直隶总督署</strong>（35元，16:30停入）：拼讲解听曾国藩、李鸿章与大堂「公生明」戒石坊故事。</div></div>
      <div class="tl-row"><span class="tl-t">15:00</span><div>☐ <strong>古莲花池</strong>（步行5分，约30元）：十大名园、行宫与莲池书院，慢逛40分。</div></div>
      <div class="tl-row"><span class="tl-t">15:50</span><div>☐ <strong>大慈阁</strong>（步行5分，免门票/登阁约10元，16:30停入）：1227年建阁，2027刚好迎800年！</div></div>
      <div class="tl-row"><span class="tl-t">16:30</span><div>☐ <strong>保定西大街 + 晚餐</strong>：17:30灯笼全亮，吃罩饼/官府菜后开车20分回美仑美奂酒店。</div></div>
    """, "#2C6E75", "行程打卡 · Day 1"),

    a6_card(4, "DAY 2", "古戏楼 + 恐龙天堂 → 返京", """
      <div class="tl-row"><span class="tl-t">08:30</span><div>☐ <strong>自然醒 + 早餐</strong>：养足精神，迎接恐龙探险日！</div></div>
      <div class="tl-row"><span class="tl-t">09:45</span><div>☐ <strong>淮军公所</strong>（距酒店约20分，25元，16:30停入）：徽派马头墙 + 砖雕 + <strong>全国现存最大清代室内大戏楼</strong>，人少超震撼！</div></div>
      <div class="tl-row"><span class="tl-t">11:15</span><div>☐ <strong>返东侧午餐</strong>：开车回深圳园/古动物馆附近（约20分），吃顿热乎午饭。</div></div>
      <div class="tl-row"><span class="tl-t">12:30</span><div>☐ <strong>中国古动物馆</strong>（全室内暖气 + 大停车场）：按手帐打卡五大展厅 + 8 件镇馆之宝！可看球幕/5D恐龙影院或租儿童导览。</div></div>
      <div class="tl-row"><span class="tl-t">15:30</span><div>☐ <strong>返京</strong>：紧邻东侧 G4 高速口，不进市区堵车，17:30 左右天黑前到家！</div></div>
    """, "#B85D19", "行程打卡 · Day 2"),

    # ==================== SHEET 2 (P05-P08): 直隶总督署(SPOT+GUIDE) + 古莲花池(SPOT+GUIDE) ====================
    scenic_checkin_card(
        5, "SPOT 1", "直隶总督署", "Day 1 · 戒石坊「公生明」与十六字《戒石铭》",
        "<strong>「公生明」来源：</strong>出自《荀子·不苟》“<strong>公生明，偏生暗</strong>”（公正无私才能明辨是非）。牌坊正面写给百姓看，背面刻着《戒石铭》正对总督抬头警醒自己：<br><strong style='color:#1E3A2F;'>“尔俸尔禄，民脂民膏；下民易虐，上天难欺。”</strong>",
        "🎯 <strong>打卡任务：</strong>站在大堂前找找「公生明」牌坊正反两面的字，并在上方描一描清代大堂吧！",
        SVG_ZONGDU, accent="#1E3A2F",
    ),
    a6_card(6, "GUIDE 1", "直隶总督署 · 现场寻宝彩蛋", """
      <div class="egg-item">☐ <strong>仪门「文东武西」</strong>：只有总督以上大官走正门，下属走侧门——<strong>文官走东、武官走西</strong>！</div>
      <div class="egg-item">☐ <strong>大堂「丹顶鹤」屏风</strong>：雍正赐「恪恭首牧」匾；丹顶鹤=<strong>一品文官</strong>（文官飞禽、武官走兽），头朝太阳代表敬皇帝。</div>
      <div class="egg-item">☐ <strong>慈禧赐匾「调鼎凝禧」</strong>：1892年李鸿章70大寿御赐；对联“栋梁华夏资良辅”。</div>
      <div class="egg-item">☐ <strong>内宅门（二门）</strong>：“大门不出，二门不迈”的二门就是办公区和居住区的分界门！</div>
      <div class="egg-item">☐ <strong>四堂墙根小洞＝灶塘</strong>：快找墙根的小圆洞！冬天从外面往屋里给总督添炭取暖用的。</div>
      <div class="egg-item">☐ <strong>清官唐执玉</strong>：把养廉银全拿去救济百姓，去世时竟不够买棺材，雍正闻讯痛哭！</div>
    """, "#1E3A2F", "纪实彩蛋 · 总督署"),
    scenic_checkin_card(
        7, "SPOT 2", "古莲花池", "Day 1 · 中国十大名园 · 皇帝行宫与书院",
        "这里曾是清代皇帝南巡的行宫，还有著名的莲池书院，冬天清幽古朴。",
        "🎯 <strong>打卡任务：</strong>数一数园子里有几座小桥，在画框里添一朵夏天盛开的莲花吧！",
        SVG_LIANCHI, accent="#2C6E75",
    ),
    a6_card(8, "GUIDE 2", "古莲花池 · 现场寻宝彩蛋", """
      <div class="egg-item">☐ <strong>800年「雪香园」&amp; 清代北大</strong>：1227年始建，雍正时李卫建<strong>莲池书院</strong>，乾隆7次视察、题诗51首！</div>
      <div class="egg-item">☐ <strong>康熙「龙飞」巨碑</strong>：春午坡东廊28方碑刻里，找康熙16岁擒鳌拜亲政后挥毫的「龙飞」二字！</div>
      <div class="egg-item">☐ <strong>元代绿野梯桥 &amp; 霸下</strong>：近800年汉白玉石桥，桥头兽首是龙生九子之一的吞水兽<strong>霸下</strong>；曲步桥分东红莲、西白莲。</div>
      <div class="egg-item" style="border-color:#B85D19; background:#FFFBF4;">☐ <strong>★ 宛虹亭「连夜逃跑」彩蛋</strong>：找找倒扣莲叶上雕的小桃子！老工匠用谐音<strong>“莲叶(连夜)拖(逃)桃”</strong>暗讽慈禧逃往西安！</div>
      <div class="egg-item">☐ <strong>别念错「小方丈」匾</strong>：梁同书88岁所书，常被错念成“小方一”，典出东海仙山「方丈」！</div>
    """, "#2C6E75", "纪实彩蛋 · 古莲花池"),

    # ==================== SHEET 3 (P09-P12): 大慈阁&西大街 + 官府菜 + 淮军公所 + 自由笔记 ====================
    scenic_checkin_card(
        9, "SPOT 3", "大慈阁 & 西大街", "Day 1 · 建阁800年地标 · 直隶第一街 & 驴火",
        "“不到大慈阁，何曾到保定”！始建于 <strong>1227 年</strong>，2027 刚好迎 <strong>800 周年</strong>；步行 5 分钟即到西大街看 17:30 亮灯、吃酥脆圆驴火。",
        "🎯 <strong>双打卡：</strong>☐ 登大慈阁看老城 ｜ 保定驴火打星：☆☆☆☆☆",
        SVG_XIDAJIE, accent="#B85D19",
    ),
    a6_card(10, "FOOD", "保定餐桌故事 · 官府菜打卡", """
      <div class="food-sub">“一道菜一个故事，一道菜一段历史” — 尝到哪道就打勾！</div>
      <div class="egg-item">☐ <strong>保定驴肉火烧</strong>：现烤酥脆圆火烧，大人肥瘦、娃点纯瘦配小米粥或驴杂汤。</div>
      <div class="egg-item">☐ <strong>李鸿章烩菜</strong>：官府名厨董茂山创制，秘诀是保定特产<strong>甜面酱</strong>，酱香浓郁！</div>
      <div class="egg-item">☐ <strong>总督豆腐 &amp; 鸡里蹦</strong>：李鸿章最爱的总督豆腐，康熙皇帝点赞的“鸡里蹦”（鸡肉+虾仁）。</div>
      <div class="egg-item">☐ <strong>官府六味骨 &amp; 阳春白雪</strong>：李鸿章宴请美国总统格兰特的名菜（三中三西六味调料）。</div>
      <div class="egg-item">☐ <strong>白肉罩饼</strong>：热汤罩大饼配薄切白肉，冬天吃一口浑身暖和！</div>
      <div class="food-rate">今日全家最爱美食：<span class="sline" style="min-width:34mm;"></span></div>
    """, "#B85D19", "保定美食打卡"),
    scenic_checkin_card(
        11, "SPOT 4", "淮军公所大戏楼", "Day 2 · 江南徽派马头墙 & 清代最大室内戏楼",
        "李鸿章主持修建，融合了江南徽派建筑和精美砖雕，室内古戏楼超级震撼！",
        "🎯 <strong>打卡任务：</strong>抬头看看大戏楼！如果让你上台演一个节目，你想演什么？",
        SVG_HUAIJUN, accent="#5B4B8A",
    ),
    a6_card(12, "NOTE", "保定古城 800 年 · 自由笔记", """
      <div style="font-size:8.2pt; color:#4B5563; margin-bottom:2mm;">📌 贴门票、盖纪念章，或写下今天在保定老城最有趣的发现：</div>
      <div class="free-note-box">
        <div class="wline" style="height:10mm;"></div>
        <div class="wline" style="height:10mm;"></div>
        <div class="wline" style="height:10mm;"></div>
        <div style="margin-top:4mm; text-align:center; font-size:7.6pt; color:#9CA3AF;">（下方留白可贴总督署 / 古莲花池 / 淮军公所门票或印章）</div>
      </div>
    """, "#5B4B8A", "古城自由记录"),

    # ==================== SHEET 4 (P13-P16): 词卡 + 展厅地图 + 宝藏1 ====================
    a6_card(13, "WORDS 1", "车上热身词卡（1~6）", """
      <div class="vc-item"><div class="vc-top"><strong>1. Fossil</strong> <span>/ˈfɒsl/</span></div><div class="vc-cn"><strong>化石</strong>：变成石头的远古生命痕迹</div></div>
      <div class="vc-item"><div class="vc-top"><strong>2. Skeleton</strong> <span>/ˈskelɪtn/</span></div><div class="vc-cn"><strong>骨架</strong>：支撑身体的全部骨头</div></div>
      <div class="vc-item"><div class="vc-top"><strong>3. Dinosaur</strong> <span>/ˈdaɪnəsɔː(r)/</span></div><div class="vc-cn"><strong>恐龙</strong>：原意是“恐怖的蜥蜴”</div></div>
      <div class="vc-item"><div class="vc-top"><strong>4. Carnivore</strong> <span>/ˈkɑːnɪvɔː(r)/</span></div><div class="vc-cn"><strong>肉食动物</strong>：牙齿尖尖、吃肉的猎手</div></div>
      <div class="vc-item"><div class="vc-top"><strong>5. Herbivore</strong> <span>/ˈhɜːbɪvɔː(r)/</span></div><div class="vc-cn"><strong>植食动物</strong>：吃树叶和植物的动物</div></div>
      <div class="vc-item"><div class="vc-top"><strong>6. Evolution</strong> <span>/ˌiːvəˈluːʃn/</span></div><div class="vc-cn"><strong>演化</strong>：生物在亿万年中慢慢变化</div></div>
    """, "#1E3A2F", "车上英文热身 1/2"),

    a6_card(14, "WORDS 2", "车上热身词卡（7~12）", """
      <div class="vc-item"><div class="vc-top"><strong>7. Extinction</strong> <span>/ɪkˈstɪŋkʃn/</span></div><div class="vc-cn"><strong>灭绝</strong>：某种生物从地球上消失</div></div>
      <div class="vc-item"><div class="vc-top"><strong>8. Mammoth</strong> <span>/ˈmæməθ/</span></div><div class="vc-cn"><strong>猛犸象</strong>：冰河时代长毛大象</div></div>
      <div class="vc-item"><div class="vc-top"><strong>9. Skull</strong> <span>/skʌl/</span></div><div class="vc-cn"><strong>头骨</strong>：保护大脑的头部骨骼</div></div>
      <div class="vc-item"><div class="vc-top"><strong>10. Meteorite</strong> <span>/ˈmiːtiəraɪt/</span></div><div class="vc-cn"><strong>陨石</strong>：外太空掉到地球的石头</div></div>
      <div class="vc-item"><div class="vc-top"><strong>11. Ice Age</strong> <span>/aɪs eɪdʒ/</span></div><div class="vc-cn"><strong>冰河时代</strong>：地球被冰雪覆盖的时期</div></div>
      <div class="vc-item"><div class="vc-top"><strong>12. Paleontologist</strong> <span>/ˌpeɪliɒnˈtɒlədʒɪst/</span></div><div class="vc-cn"><strong>古生物学家</strong>：Today I am a paleontologist!</div></div>
    """, "#1E3A2F", "车上英文热身 2/2"),

    a6_card(15, "MAP", "五大常设展厅打卡", """
      <div class="hall-item"><span class="h-box">☐</span><div><strong>第1站｜地球脉动</strong><br>矿石、天外陨石、喜马拉雅岩石与大陆漂移铁证<strong>水龙兽</strong></div></div>
      <div class="hall-item"><span class="h-box">☐</span><div><strong>第2站｜远古海洋</strong><br>生命从水里走向陆地，寻找“地球第一张脸”<strong>奇迹秀山鱼</strong></div></div>
      <div class="hall-item"><span class="h-box">☐</span><div><strong>第3站｜恐龙帝国</strong><br><strong>马门溪龙、董氏中华猛龙、五彩冠龙</strong>与 3D <strong>哈密翼龙蛋</strong></div></div>
      <div class="hall-item"><span class="h-box">☐</span><div><strong>第4站｜哺乳新生</strong><br>走进冰河时代，邂逅巨型<strong>猛犸象</strong>与最长脸<strong>埃氏马</strong></div></div>
      <div class="hall-item"><span class="h-box">☐</span><div><strong>第5站｜灭绝之殇</strong><br>认识生物大灭绝，学会珍惜并守护今天的野生动物</div></div>
    """, "#2C6E75", "博物馆参观动线"),

    treasure_card(
        16, "No.1", "水龙兽", "Lystrosaurus · The Great Survivor", "地球脉动展厅",
        "2.5 亿年前大灭绝里的“幸运冠军”，体长约 1 米，敦实得像只小猪！科学家在中国、非洲和南极洲都挖到过它，是<strong>远古大陆曾经连在一起</strong>的关键铁证。",
        "\"Lystrosaurus was a tough <strong>survivor</strong> (幸存者) across the ancient supercontinent!\"",
        "🎯 <strong>现场观察任务：</strong>仔细看看它的嘴巴前端，有几颗往下长的小獠牙？<br><div class='ans-row'>答：<span class='sline'></span> 颗</div>",
        accent="#1E3A2F",
    ),

    # ==================== SHEET 5 (P17-P20): 镇馆之宝 No.2 ~ No.5 ====================
    treasure_card(
        17, "No.2", "奇迹秀山鱼", "Miraculous Fish · Earliest Jawed Fish", "远古海洋展厅",
        "生活在 4.36 亿年前，是世界<strong>最早头尾完整保存的有颌（有下巴）鱼类</strong>，被誉为“地球第一张脸”！全长其实只有约 <strong>3 厘米</strong>，要睁大眼睛仔细找哦。",
        "\"This tiny fish is our super ancient ancestor with a <strong>jaw</strong> (下巴)!\"",
        "🎯 <strong>现场观察任务：</strong>凑近展柜找一找，它和你的大拇指比，谁更长？<br><div class='ans-row'>答：<span class='sline' style='min-width:34mm;'></span></div>",
        accent="#2C6E75",
    ),
    treasure_card(
        18, "No.3", "董氏中华猛龙", "Sinraptor dongi · Star Treasure", "恐龙帝国 · 头号宝藏",
        "<strong>全世界唯一接近完整保存的中华猛龙骨骼化石！</strong>体长约 7.6 米、身高近 3 米，是 1.6 亿年前侏罗纪奔跑极快的顶级肉食霸主。",
        "\"Sinraptor was a fast <strong>carnivore</strong> (肉食恐龙) with razor-sharp teeth!\"",
        "🎯 <strong>现场观察任务：</strong>观察它的前爪和强壮的后腿，它是靠两脚跑还是四脚跑？<br><div class='ans-row'>答：<span class='sline' style='min-width:34mm;'></span></div>",
        accent="#B85D19", star=True,
    ),
    treasure_card(
        19, "No.4", "马门溪龙", "Mamenchisaurus · Long-Neck Giant", "恐龙帝国展厅",
        "超级长脖子巨龙！体长可达约 <strong>35 米</strong>（相当于 3 辆大公交车首尾相连），光脖子就占了全身一半长度，原地不动就能吃到高处嫩叶。",
        "\"It was a gentle <strong>herbivore</strong> (植食恐龙) with a super long neck!\"",
        "🎯 <strong>现场观察任务：</strong>站到它的大腿旁边比一比，你的身高大概到它的哪个位置？<br><div class='ans-row'>答：<span class='sline' style='min-width:36mm;'></span></div>",
        accent="#B85D19",
    ),
    treasure_card(
        20, "No.5", "五彩冠龙", "Guanlong · Ancestor of T-Rex", "恐龙帝国展厅",
        "霸王龙家族的早期“老祖宗”！虽只有约 3 米长，却是最早的暴龙类成员之一。头顶长着一道精致的中空薄骨冠，像戴了一顶小皇冠。",
        "\"Guanlong means 'Crowned Dragon' — it wears a thin <strong>crown</strong> (皇冠)!\"",
        "🎯 <strong>现场观察任务：</strong>猜猜它头顶薄薄的“小皇冠”用来干嘛？（圈出答案）<br><div class='ans-row'>[ &nbsp;打架顶撞 &nbsp;/&nbsp; 耍帅吸引伙伴 &nbsp;]</div>",
        accent="#B85D19",
    ),

    # ==================== SHEET 6 (P21-P24): 镇馆之宝 No.6 ~ No.8 + 时代速记 ====================
    treasure_card(
        21, "No.6", "天山哈密翼龙蛋", "3D Pterosaur Eggs", "恐龙帝国展厅",
        "世界极其罕见的 <strong>3D 立体保存</strong>翼龙蛋化石，科学家扫描还在里面看到了未出生的翼龙小宝宝！",
        "\"Fun fact: <strong>Pterosaurs</strong> (翼龙) are flying reptiles, NOT dinosaurs!\"",
        "🎯 <strong>现场观察任务：</strong>猜一猜，这些翼龙蛋是像鸡蛋的硬壳，还是像龟蛋的软壳？<br><div class='ans-row'>答：<span class='sline' style='min-width:34mm;'></span></div>",
        accent="#B85D19",
    ),
    treasure_card(
        22, "No.7", "埃氏马头骨", "Equus eisenmannae · Longest Skull", "哺乳新生展厅",
        "<strong>世界上已知个体最大、脸最长的马！</strong>光一个头骨长度就约 <strong>73 厘米</strong>，超长脸既方便嚼硬草，低头吃草时眼睛还能随时提防剑齿虎偷袭。",
        "\"Why the long face? This giant horse had the biggest <strong>skull</strong> (头骨)!\"",
        "🎯 <strong>现场观察任务：</strong>隔空用手掌比一比，它的头骨大概有你几个手掌长？<br><div class='ans-row'>答：<span class='sline'></span> 个手掌</div>",
        accent="#5B4B8A",
    ),
    treasure_card(
        23, "No.8", "猛犸象", "Mammoth · Ice Age Giant", "哺乳新生展厅",
        "冰河时代巨无霸！浑身披着厚厚长毛和厚脂肪御寒，耳朵比现代非洲象小（防止冻伤），弯曲大长牙平均可达约 <strong>2.5 米</strong>长！",
        "\"Mammoths used their curved <strong>tusks</strong> (长牙) to clear snow and find grass!\"",
        "🎯 <strong>现场观察任务：</strong>猜一猜，它在冰天雪地里除了吓退天敌，大长牙还能干嘛？<br><div class='ans-row'>答：<span class='sline' style='min-width:38mm;'></span></div>",
        accent="#5B4B8A",
    ),
    a6_card(24, "ERA", "恐龙三大时期 & 冷知识", """
      <div class="era-box"><strong>三叠纪</strong>（约2.5亿~2亿年前）<br>恐龙刚诞生个头较小；幸存者<strong>水龙兽</strong>遍布大地。</div>
      <div class="era-box" style="border-left-color:#B85D19;"><strong>侏罗纪</strong>（约2亿~1.45亿年前）<br>巨龙黄金时代！<strong>马门溪龙、中华猛龙、五彩冠龙</strong>登场。</div>
      <div class="era-box" style="border-left-color:#2C6E75;"><strong>白垩纪</strong>（约1.45亿~6600万年前）<br>霸王龙、哈密翼龙登场，最后因小行星撞击落幕。</div>
      <div class="fact-card">
        <div style="font-weight:700; color:#B85D19; margin-bottom:1mm;">💡 冷知识彩蛋 Did You Know?</div>
        <div>1. <strong>鸟类是活着的恐龙！</strong>麻雀、小鸡都是恐龙后代。</div>
        <div>2. 剑龙和霸王龙隔了 <strong>8000多万年</strong>，比霸王龙离我们还远。</div>
        <div>3. 天上飞的（翼龙）、海里游的（沧龙/鱼龙）都<strong>不是恐龙</strong>！</div>
      </div>
    """, "#1E3A2F", "古生物速记"),

    # ==================== SHEET 7 (P25-P28): 口语 + 挑战 + 淡色手绘底图笔记 + 证书 ====================
    a6_card(25, "SPEAK", "给地球写句话 & 5句口语", """
      <div class="earth-card">
        <div style="font-weight:700; color:#2C6E75; font-size:8.6pt;">🌍 逛完「灭绝之殇展厅」，给地球写一句话：</div>
        <div class="wline"></div>
        <div class="wline"></div>
      </div>
      <div style="font-weight:700; color:#1E3A2F; font-size:8.8pt; margin:3mm 0 1.5mm;">🗣️ 逛馆必备 5 句英文口语：</div>
      <div class="sp-item"><strong>1. Look at that huge skeleton!</strong><span>快看那具超大的骨架！</span></div>
      <div class="sp-item"><strong>2. Was it a carnivore or a herbivore?</strong><span>它是肉食还是植食恐龙？</span></div>
      <div class="sp-item"><strong>3. This fossil is millions of years old!</strong><span>这块化石有几千万岁啦！</span></div>
      <div class="sp-item"><strong>4. Which dinosaur is your favorite?</strong><span>你最喜欢哪一种恐龙？</span></div>
      <div class="sp-item"><strong>5. We should protect wild animals!</strong><span>我们要一起保护野生动物！</span></div>
    """, "#2C6E75", "思考与口语"),

    a6_card(26, "QUIZ", "探险家大挑战", """
      <div style="font-weight:700; color:#1E3A2F; font-size:8.8pt; margin-bottom:1.5mm;">⚡ 挑战 1：英文单词配对（填字母）</div>
      <div class="q-box">
        <div class="q-pairs">
          <span>1. Fossil ( &nbsp;&nbsp; )</span>
          <span>2. Carnivore ( &nbsp;&nbsp; )</span>
          <span>3. Herbivore ( &nbsp;&nbsp; )</span>
          <span>4. Mammoth ( &nbsp;&nbsp; )</span>
          <span>5. Skull ( &nbsp;&nbsp; )</span>
          <span>6. Extinction ( &nbsp;&nbsp; )</span>
        </div>
        <div class="q-opts">
          A.冰河长毛猛犸象 &nbsp; B.吃植物的恐龙 &nbsp; C.变成石头的遗迹<br>
          D.尖牙吃肉的猎手 &nbsp; E.彻底消失灭绝 &nbsp; F.保护大脑的头骨
        </div>
      </div>
      <div style="font-weight:700; color:#B85D19; font-size:8.8pt; margin:3mm 0 1.5mm;">🧠 挑战 2：真假大考验（画 √ 或 ×）</div>
      <div class="q-box" style="line-height:1.65;">
        <div>1. 在天上飞的翼龙属于恐龙家族。（ &nbsp;&nbsp; ）</div>
        <div>2. 五彩冠龙是霸王龙家族早期祖先。（ &nbsp;&nbsp; ）</div>
        <div>3. 鸟类其实是恐龙演化留下的后代。（ &nbsp;&nbsp; ）</div>
        <div>4. 水龙兽证明远古大陆曾连在一起。（ &nbsp;&nbsp; ）</div>
      </div>
      <div class="ans-upside">家长参考答案：1C 2D 3B 4A 5F 6E ｜ 1× 2√ 3√ 4√</div>
    """, "#B85D19", "探险大挑战"),

    a6_card(27, "DRAW", "探险家手绘笔记", f"""
      <div style="font-size:8.2pt; color:#4B5563; margin-bottom:1.8mm;">🎨 照着淡色恐龙/菊石线稿描一描，或画下你最爱的化石：</div>
      <div class="sketch-frame">
        <div class="sc-bg" style="opacity:0.26;">{SVG_DINO_TRACE}</div>
      </div>
      <div class="field-row" style="margin-bottom:2mm;">中文名：<span class="line-fill"></span></div>
      <div class="field-row" style="margin-bottom:2mm;">英文名：<span class="line-fill"></span></div>
      <div class="field-row" style="margin-bottom:0;">喜欢原因：<span class="line-fill"></span></div>
    """, "#2C6E75", "手绘记录"),

    a6_card(28, "AWARD", "小小古生物学家认证", """
      <div class="cert-card">
        <div class="cert-head">🏆 通关认证证书 🏆</div>
        <div class="cert-body">
          兹证明小小探险家<br>
          <span class="cert-name"></span><br>
          顺利完成 <strong>2027 元旦保定亲子自驾<br>&amp; 中国古动物馆</strong>科学寻宝之旅！
        </div>
        <div class="cert-stars">今日自评：☆☆☆☆☆</div>
        <div class="cert-sign">爸妈签字：<span class="sline" style="min-width:26mm;"></span></div>
      </div>
      <div class="cert-stamp">博物馆纪念章 / 贴纸留念区</div>
    """, "#B85D19", "通关认证"),
]

SHEETS = ""
for idx in range(0, len(CARDS), 4):
    chunk = "".join(CARDS[idx:idx + 4])
    SHEETS += f'<section class="a4-sheet">{chunk}</section>\n'

HTML = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>2027 元旦保定亲子攻略 & 中国古动物馆 A6 活页探险本（24卡含景点淡色手绘底图）</title>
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
    padding: 15.5mm 6mm 5.5mm 6mm;
    position: relative;
    overflow: hidden;
    display: flex;
    flex-direction: column;
  }}

  /* Exact 19-38-19 mm punch alignment circles at y = 7.0 mm from top edge */
  .punch-bar {{
    position: absolute;
    top: 0;
    left: 0;
    width: 105mm;
    height: 14.5mm;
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
    gap: 2.2mm;
    border-bottom: 1.6px solid #1E3A2F;
    padding-bottom: 2mm;
    margin-bottom: 3mm;
  }}
  .a6-badge {{
    color: #fff;
    font-size: 7.5pt;
    font-weight: 700;
    padding: 0.7mm 2.2mm;
    border-radius: 4px;
    white-space: nowrap;
  }}
  .a6-title {{
    font-family: "Noto Serif CJK SC", serif;
    font-size: 11.5pt;
    font-weight: 700;
    color: #1E3A2F;
    line-height: 1.15;
  }}
  .a6-body {{
    flex: 1;
    font-size: 8.8pt;
    line-height: 1.45;
    display: flex;
    flex-direction: column;
  }}
  .a6-foot {{
    display: flex;
    justify-content: space-between;
    font-size: 7pt;
    color: #9CA3AF;
    border-top: 0.6px dashed #E5E7EB;
    padding-top: 1.5mm;
    margin-top: 1.5mm;
  }}

  /* Scenic Check-in & Traceable Sketch Cards (P05-P08) */
  .sc-sub {{
    font-size: 7.6pt;
    color: #2C6E75;
    font-weight: 700;
    margin-bottom: 1.4mm;
  }}
  .sc-fact {{
    font-size: 8.2pt;
    color: #374151;
    background: #F8F6F0;
    border: 0.9px solid #DDD6C5;
    border-radius: 6px;
    padding: 1.8mm 2.6mm;
    margin-bottom: 2.2mm;
    line-height: 1.38;
  }}
  .sc-canvas {{
    flex: 1;
    position: relative;
    border: 1.4px dashed #94A3B8;
    border-radius: 8px;
    background: #FCFBF9;
    overflow: hidden;
    margin-bottom: 2.2mm;
    min-height: 44mm;
  }}
  .sc-bg {{
    position: absolute;
    inset: 4mm 3mm 2mm 3mm;
    opacity: 0.30; /* Faint tracing / writing guide — crisp in color & B&W! */
    pointer-events: none;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .sc-canvas-label {{
    position: relative;
    z-index: 2;
    font-size: 6.8pt;
    color: #64748B;
    padding: 1.6mm 2.4mm;
  }}
  .sc-stamp {{
    position: absolute;
    right: 2.5mm;
    bottom: 2.5mm;
    z-index: 3;
    width: 17mm;
    height: 17mm;
    border: 1.4px dashed #B85D19;
    border-radius: 50%;
    background: rgba(255, 251, 245, 0.88);
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    font-size: 6.8pt;
    font-weight: 700;
    color: #B85D19;
    line-height: 1.2;
  }}
  .sc-mission {{
    font-size: 8.2pt;
    color: #9A3412;
    background: #FFF7ED;
    border: 1px dashed #FDBA74;
    border-radius: 6px;
    padding: 1.8mm 2.6mm;
    line-height: 1.4;
  }}

  /* Guide Easter Eggs & Food Cards (P09-P12) */
  .egg-item {{
    background: #F8F6F0;
    border: 0.9px solid #DDD6C5;
    border-radius: 5px;
    padding: 1.7mm 2.4mm;
    margin-bottom: 1.8mm;
    font-size: 7.9pt;
    line-height: 1.38;
  }}
  .food-sub {{
    font-size: 7.5pt;
    color: #B85D19;
    font-weight: 700;
    margin-bottom: 1.8mm;
  }}
  .food-rate {{
    margin-top: auto;
    font-size: 8.3pt;
    font-weight: 700;
    color: #1E3A2F;
    padding-top: 1.5mm;
  }}
  .free-note-box {{
    flex: 1;
    border: 1.4px dashed #94A3B8;
    border-radius: 8px;
    padding: 3mm 3.5mm;
    background: #FCFBF9;
  }}

  /* Cover & Fields */
  .hero-card {{
    background: #1E3A2F;
    color: #FFFFFF;
    border-radius: 8px;
    padding: 4.5mm 4.5mm;
    margin-bottom: 4.5mm;
  }}
  .hero-sub {{
    font-size: 7.2pt;
    letter-spacing: 0.8px;
    color: #F4C48E;
    font-weight: 700;
    margin-bottom: 1.5mm;
  }}
  .hero-title {{
    font-family: "Noto Serif CJK SC", serif;
    font-size: 13pt;
    font-weight: 700;
    line-height: 1.3;
    margin-bottom: 2.5mm;
  }}
  .hero-chips {{
    display: flex;
    flex-wrap: wrap;
    gap: 1.5mm;
    font-size: 7.4pt;
  }}
  .hero-chips span {{
    background: rgba(255,255,255,0.14);
    padding: 0.6mm 2mm;
    border-radius: 3px;
  }}
  .field-row {{
    display: flex;
    align-items: baseline;
    font-size: 9.2pt;
    margin-bottom: 3.5mm;
    font-weight: 700;
    color: #1F2933;
  }}
  .line-fill {{
    flex: 1;
    border-bottom: 1.2px solid #4B5563;
    margin-left: 1.5mm;
    height: 4.5mm;
  }}
  .sline {{
    display: inline-block;
    border-bottom: 1.2px solid #4B5563;
    min-width: 14mm;
    height: 4.5mm;
  }}
  .polite-box {{
    background: #EEF6F7;
    color: #2C6E75;
    border: 1px solid #C2E0E3;
    border-radius: 6px;
    padding: 2.2mm 3mm;
    font-size: 8.2pt;
    margin-top: 2mm;
  }}

  /* Prep & Itinerary */
  .prep-item {{
    display: flex;
    gap: 2mm;
    align-items: flex-start;
    margin-bottom: 2.4mm;
    font-size: 8.3pt;
    line-height: 1.4;
  }}
  .prep-item span {{
    color: #B85D19;
    font-size: 10pt;
    line-height: 1.1;
  }}
  .budget-card {{
    background: #FFF7ED;
    border: 1px solid #FDBA74;
    border-radius: 6px;
    padding: 2.4mm 3mm;
    font-size: 8pt;
    margin-top: 2mm;
  }}
  .tl-row {{
    display: flex;
    gap: 2.2mm;
    align-items: flex-start;
    margin-bottom: 2.2mm;
    font-size: 8.2pt;
    line-height: 1.38;
  }}
  .tl-t {{
    flex: 0 0 12mm;
    background: #EAE5D8;
    color: #1E3A2F;
    font-weight: 700;
    font-size: 7.6pt;
    text-align: center;
    padding: 0.6mm 0.5mm;
    border-radius: 4px;
    margin-top: 0.3mm;
  }}

  /* Vocab Cards */
  .vc-item {{
    background: #F8F6F0;
    border: 0.9px solid #DDD6C5;
    border-radius: 6px;
    padding: 2.2mm 3mm;
    margin-bottom: 2.2mm;
  }}
  .vc-top {{
    font-size: 9.8pt;
    color: #1E3A2F;
  }}
  .vc-top span {{
    font-size: 7.8pt;
    color: #6B7280;
    margin-left: 3px;
  }}
  .vc-cn {{
    font-size: 8.4pt;
    color: #374151;
    margin-top: 0.5mm;
  }}

  /* 5 Hall Map */
  .hall-item {{
    display: flex;
    gap: 2.4mm;
    align-items: flex-start;
    border: 1px solid #D1D5DB;
    border-radius: 6px;
    padding: 2.5mm 3mm;
    margin-bottom: 2.4mm;
    font-size: 8.4pt;
    line-height: 1.4;
    background: #FCFBFA;
  }}
  .h-box {{
    font-size: 12pt;
    color: #B85D19;
    line-height: 1;
  }}

  /* Individual Treasure Cards */
  .t-meta-row {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 2.5mm;
  }}
  .t-en {{
    font-size: 7.6pt;
    color: #2C6E75;
    font-weight: 700;
  }}
  .t-hall {{
    font-size: 7.2pt;
    background: #F3F4F6;
    color: #4B5563;
    padding: 0.5mm 2mm;
    border-radius: 8px;
    white-space: nowrap;
  }}
  .t-card-main {{
    border: 1px solid #DDD6C5;
    background: #FBF9F4;
    border-radius: 7px;
    padding: 3mm 3.2mm;
    margin-bottom: 3mm;
  }}
  .t-desc {{
    font-size: 9pt;
    line-height: 1.5;
    color: #1F2933;
    margin-bottom: 2.5mm;
  }}
  .t-tip {{
    font-size: 8.2pt;
    color: #2C6E75;
    background: #EEF6F7;
    border-left: 2.5px solid #2C6E75;
    padding: 1.4mm 2.4mm;
    border-radius: 0 4px 4px 0;
  }}
  .t-task {{
    font-size: 8.8pt;
    color: #9A3412;
    background: #FFF7ED;
    border: 1.1px dashed #FDBA74;
    border-radius: 7px;
    padding: 2.6mm 3mm;
    margin-bottom: 3mm;
    line-height: 1.5;
  }}
  .ans-row {{
    margin-top: 1.5mm;
    font-weight: 700;
  }}
  .t-bottom-stamp {{
    display: flex;
    justify-content: flex-end;
    margin-top: auto;
  }}
  .t-stamp-box {{
    width: 24mm;
    height: 16mm;
    border: 1.4px dashed #B85D19;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 7.4pt;
    color: #B85D19;
    background: #FFFDF9;
  }}

  /* Era & Facts */
  .era-box {{
    background: #F8F6F0;
    border-left: 3px solid #1E3A2F;
    border-radius: 0 5px 5px 0;
    padding: 2.2mm 3mm;
    margin-bottom: 2.4mm;
    font-size: 8.5pt;
    line-height: 1.42;
  }}
  .fact-card {{
    background: #FFFBF2;
    border: 1.1px solid #E8C59E;
    border-radius: 7px;
    padding: 2.8mm 3.2mm;
    font-size: 8.3pt;
    line-height: 1.5;
    margin-top: 2mm;
  }}

  /* Earth Note & 5 Phrases */
  .earth-card {{
    background: #F2F9F9;
    border: 1.2px solid #2C6E75;
    border-radius: 7px;
    padding: 2.8mm 3.2mm;
  }}
  .wline {{
    border-bottom: 1.1px dashed #64748B;
    height: 8.5mm;
  }}
  .sp-item {{
    border-bottom: 0.7px dashed #E5E7EB;
    padding: 1.6mm 0;
    font-size: 8.3pt;
    line-height: 1.35;
  }}
  .sp-item:last-child {{ border-bottom: none; }}
  .sp-item span {{
    display: block;
    font-size: 7.6pt;
    color: #6B7280;
    padding-left: 3.5mm;
  }}

  /* Quiz */
  .q-box {{
    background: #FBF9F4;
    border: 1px solid #DDD6C5;
    border-radius: 6px;
    padding: 2.5mm 3mm;
    font-size: 8.3pt;
  }}
  .q-pairs {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.5mm;
    font-weight: 700;
    margin-bottom: 2mm;
  }}
  .q-opts {{
    font-size: 7.6pt;
    color: #4B5563;
    border-top: 0.7px dashed #D1D5DB;
    padding-top: 1.5mm;
    line-height: 1.5;
  }}
  .ans-upside {{
    font-size: 6.8pt;
    color: #9CA3AF;
    text-align: right;
    margin-top: 2.5mm;
    transform: rotate(180deg);
  }}

  /* Sketch with faint dino/ammonite background */
  .sketch-frame {{
    position: relative;
    border: 1.5px dashed #1E3A2F;
    border-radius: 8px;
    height: 75mm;
    background: #FCFBFA;
    margin-bottom: 3mm;
    overflow: hidden;
  }}

  /* Certificate */
  .cert-card {{
    border: 2.2px double #B85D19;
    border-radius: 9px;
    padding: 5mm 4mm;
    background: #FFFBF4;
    text-align: center;
    margin-bottom: 4mm;
  }}
  .cert-head {{
    font-family: "Noto Serif CJK SC", serif;
    font-size: 12pt;
    font-weight: 700;
    color: #B85D19;
    margin-bottom: 3.5mm;
  }}
  .cert-body {{
    font-size: 9pt;
    line-height: 1.75;
    margin-bottom: 3.5mm;
  }}
  .cert-name {{
    display: inline-block;
    border-bottom: 1.4px solid #1E3A2F;
    min-width: 34mm;
    height: 6mm;
    margin: 1mm 0;
  }}
  .cert-stars {{
    font-size: 10.5pt;
    color: #B85D19;
    letter-spacing: 2px;
    margin-bottom: 3.5mm;
  }}
  .cert-sign {{
    font-size: 9pt;
    font-weight: 700;
  }}
  .cert-stamp {{
    border: 1.3px dashed #CBD5E1;
    border-radius: 8px;
    height: 26mm;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 8.2pt;
    color: #9CA3AF;
  }}
</style>
</head>
<body>
{SHEETS}
</body>
</html>
"""

html_path = os.path.join(OUT_DIR, "baoding_2027_A4_to_A6_binder.html")
pdf_path = os.path.join(OUT_DIR, "baoding_2027_A4_to_A6_binder.pdf")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(HTML)

subprocess.run([
    "chromium-browser",
    "--headless",
    "--disable-gpu",
    "--no-sandbox",
    "--disable-dev-shm-usage",
    "--print-to-pdf-no-header",
    f"--print-to-pdf={pdf_path}",
    f"file://{html_path}",
], check=True)
print("Generated V3 24-card A6 binder PDF:", pdf_path, os.path.getsize(pdf_path), "bytes")
