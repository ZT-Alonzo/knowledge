"""
V2 Upgraded A4 4-up -> 20x A6 (105 x 148.5 mm) Explorer Binder Cards
(5 sheets of A4, zero wasted paper, large kid-friendly typography, full Baoding itinerary included!)

Fits the 3D-printed A6 Short-Edge Binder:
  - Top 15 mm clear binding zone
  - Exact 19-38-19 mm punch alignment circles at x = 14.5, 33.5, 71.5, 90.5 mm (y = 7.0 mm)
  - Center alignment dot at x = 52.5 mm
"""

import os
import subprocess

OUT_DIR = "/mnt/storage01/alonzo/bvac/baoding_2027"
os.makedirs(OUT_DIR, exist_ok=True)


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
        <span>P.{num:02d} / 20</span>
      </div>
    </div>
    """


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
    # ==================== P01: 封面 & 探险家通行证 ====================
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

    # ==================== P02: 行前准备 & 预算速查 ====================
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

    # ==================== P03: Day 1 完整行程 ====================
    a6_card(3, "DAY 1", "清代官署 + 直隶第一街", """
      <div class="tl-row"><span class="tl-t">09:30</span><div>☐ <strong>北京出发</strong>：G4 京港澳高速直达保定（1.5~2h）。</div></div>
      <div class="tl-row"><span class="tl-t">11:30</span><div>☐ <strong>保定驴火（或先放行李）</strong>：闫家/永茂/三春驴肉火烧（圆火烧肥瘦；娃纯瘦+小米粥/驴杂汤）；备选白运章包子。</div></div>
      <div class="tl-row"><span class="tl-t">13:30</span><div>☐ <strong>直隶总督署</strong>（35元，16:30停入）：拼讲解听曾国藩、李鸿章与大堂断案故事。</div></div>
      <div class="tl-row"><span class="tl-t">15:10</span><div>☐ <strong>古莲花池</strong>（步行5分，约30元，17:30闭园）：十大名园、皇帝行宫与莲池书院，慢逛45分钟。</div></div>
      <div class="tl-row"><span class="tl-t">16:10</span><div>☐ <strong>保定西大街</strong>（免费）：明清民国古街，从黄昏逛到17:30灯笼全亮，元旦氛围绝佳！</div></div>
      <div class="tl-row"><span class="tl-t">18:30</span><div>☐ <strong>晚餐 + 回酒店</strong>：直隶安家罩饼或官府菜；饭后开车约20分钟回美仑美奂深圳园酒店休息。</div></div>
    """, "#2C6E75", "行程打卡 · Day 1"),

    # ==================== P04: Day 2 完整行程 ====================
    a6_card(4, "DAY 2", "古戏楼 + 恐龙天堂 → 返京", """
      <div class="tl-row"><span class="tl-t">08:30</span><div>☐ <strong>自然醒 + 早餐</strong>：养足精神，迎接恐龙探险日！</div></div>
      <div class="tl-row"><span class="tl-t">09:45</span><div>☐ <strong>淮军公所</strong>（距酒店约20分，25元，16:30停入）：徽派马头墙 + 砖雕 + <strong>全国现存最大清代室内大戏楼</strong>，人少超震撼！</div></div>
      <div class="tl-row"><span class="tl-t">11:15</span><div>☐ <strong>返东侧午餐</strong>：开车回深圳园/古动物馆附近（约20分），吃顿热乎午饭。</div></div>
      <div class="tl-row"><span class="tl-t">12:30</span><div>☐ <strong>中国古动物馆</strong>（全室内暖气 + 大停车场）：按手帐打卡五大展厅 + 8 件镇馆之宝！可看球幕/5D恐龙影院或租儿童导览。</div></div>
      <div class="tl-row"><span class="tl-t">15:30</span><div>☐ <strong>返京</strong>：紧邻东侧 G4 高速口，不进市区堵车，17:30 左右天黑前到家！</div></div>
    """, "#B85D19", "行程打卡 · Day 2"),

    # ==================== P05: 车上热身英文词卡 (1~6) ====================
    a6_card(5, "WORDS 1", "车上热身词卡（1~6）", """
      <div class="vc-item"><div class="vc-top"><strong>1. Fossil</strong> <span>/ˈfɒsl/</span></div><div class="vc-cn"><strong>化石</strong>：变成石头的远古生命痕迹</div></div>
      <div class="vc-item"><div class="vc-top"><strong>2. Skeleton</strong> <span>/ˈskelɪtn/</span></div><div class="vc-cn"><strong>骨架</strong>：支撑身体的全部骨头</div></div>
      <div class="vc-item"><div class="vc-top"><strong>3. Dinosaur</strong> <span>/ˈdaɪnəsɔː(r)/</span></div><div class="vc-cn"><strong>恐龙</strong>：原意是“恐怖的蜥蜴”</div></div>
      <div class="vc-item"><div class="vc-top"><strong>4. Carnivore</strong> <span>/ˈkɑːnɪvɔː(r)/</span></div><div class="vc-cn"><strong>肉食动物</strong>：牙齿尖尖、吃肉的猎手</div></div>
      <div class="vc-item"><div class="vc-top"><strong>5. Herbivore</strong> <span>/ˈhɜːbɪvɔː(r)/</span></div><div class="vc-cn"><strong>植食动物</strong>：吃树叶和植物的动物</div></div>
      <div class="vc-item"><div class="vc-top"><strong>6. Evolution</strong> <span>/ˌiːvəˈluːʃn/</span></div><div class="vc-cn"><strong>演化</strong>：生物在亿万年中慢慢变化</div></div>
    """, "#1E3A2F", "车上英文热身 1/2"),

    # ==================== P06: 车上热身英文词卡 (7~12) ====================
    a6_card(6, "WORDS 2", "车上热身词卡（7~12）", """
      <div class="vc-item"><div class="vc-top"><strong>7. Extinction</strong> <span>/ɪkˈstɪŋkʃn/</span></div><div class="vc-cn"><strong>灭绝</strong>：某种生物从地球上消失</div></div>
      <div class="vc-item"><div class="vc-top"><strong>8. Mammoth</strong> <span>/ˈmæməθ/</span></div><div class="vc-cn"><strong>猛犸象</strong>：冰河时代长毛大象</div></div>
      <div class="vc-item"><div class="vc-top"><strong>9. Skull</strong> <span>/skʌl/</span></div><div class="vc-cn"><strong>头骨</strong>：保护大脑的头部骨骼</div></div>
      <div class="vc-item"><div class="vc-top"><strong>10. Meteorite</strong> <span>/ˈmiːtiəraɪt/</span></div><div class="vc-cn"><strong>陨石</strong>：外太空掉到地球的石头</div></div>
      <div class="vc-item"><div class="vc-top"><strong>11. Ice Age</strong> <span>/aɪs eɪdʒ/</span></div><div class="vc-cn"><strong>冰河时代</strong>：地球被冰雪覆盖的时期</div></div>
      <div class="vc-item"><div class="vc-top"><strong>12. Paleontologist</strong> <span>/ˌpeɪliɒnˈtɒlədʒɪst/</span></div><div class="vc-cn"><strong>古生物学家</strong>：Today I am a paleontologist!</div></div>
    """, "#1E3A2F", "车上英文热身 2/2"),

    # ==================== P07: 五大常设展厅打卡地图 ====================
    a6_card(7, "MAP", "五大常设展厅打卡", """
      <div class="hall-item"><span class="h-box">☐</span><div><strong>第1站｜地球脉动</strong><br>矿石、天外陨石、喜马拉雅岩石与大陆漂移铁证<strong>水龙兽</strong></div></div>
      <div class="hall-item"><span class="h-box">☐</span><div><strong>第2站｜远古海洋</strong><br>生命从水里走向陆地，寻找“地球第一张脸”<strong>奇迹秀山鱼</strong></div></div>
      <div class="hall-item"><span class="h-box">☐</span><div><strong>第3站｜恐龙帝国</strong><br><strong>马门溪龙、董氏中华猛龙、五彩冠龙</strong>与 3D <strong>哈密翼龙蛋</strong></div></div>
      <div class="hall-item"><span class="h-box">☐</span><div><strong>第4站｜哺乳新生</strong><br>走进冰河时代，邂逅巨型<strong>猛犸象</strong>与最长脸<strong>埃氏马</strong></div></div>
      <div class="hall-item"><span class="h-box">☐</span><div><strong>第5站｜灭绝之殇</strong><br>认识生物大灭绝，学会珍惜并守护今天的野生动物</div></div>
    """, "#2C6E75", "博物馆参观动线"),

    # ==================== P08 ~ P15: 8 件镇馆之宝（1 宝 1 卡，大字爽读！） ====================
    treasure_card(
        8, "No.1", "水龙兽", "Lystrosaurus · The Great Survivor", "地球脉动展厅",
        "2.5 亿年前大灭绝里的“幸运冠军”，体长约 1 米，敦实得像只小猪！科学家在中国、非洲和南极洲都挖到过它，是<strong>远古大陆曾经连在一起</strong>的关键铁证。",
        "\"Lystrosaurus was a tough <strong>survivor</strong> (幸存者) across the ancient supercontinent!\"",
        "🎯 <strong>现场观察任务：</strong>仔细看看它的嘴巴前端，有几颗往下长的小獠牙？<br><div class='ans-row'>答：<span class='sline'></span> 颗</div>",
        accent="#1E3A2F",
    ),
    treasure_card(
        9, "No.2", "奇迹秀山鱼", "Miraculous Fish · Earliest Jawed Fish", "远古海洋展厅",
        "生活在 4.36 亿年前，是世界<strong>最早头尾完整保存的有颌（有下巴）鱼类</strong>，被誉为“地球第一张脸”！全长其实只有约 <strong>3 厘米</strong>，要睁大眼睛仔细找哦。",
        "\"This tiny fish is our super ancient ancestor with a <strong>jaw</strong> (下巴)!\"",
        "🎯 <strong>现场观察任务：</strong>凑近展柜找一找，它和你的大拇指比，谁更长？<br><div class='ans-row'>答：<span class='sline' style='min-width:34mm;'></span></div>",
        accent="#2C6E75",
    ),
    treasure_card(
        10, "No.3", "董氏中华猛龙", "Sinraptor dongi · Star Treasure", "恐龙帝国 · 头号宝藏",
        "<strong>全世界唯一接近完整保存的中华猛龙骨骼化石！</strong>体长约 7.6 米、身高近 3 米，是 1.6 亿年前侏罗纪奔跑极快的顶级肉食霸主。",
        "\"Sinraptor was a fast <strong>carnivore</strong> (肉食恐龙) with razor-sharp teeth!\"",
        "🎯 <strong>现场观察任务：</strong>观察它的前爪和强壮的后腿，它是靠两脚跑还是四脚跑？<br><div class='ans-row'>答：<span class='sline' style='min-width:34mm;'></span></div>",
        accent="#B85D19", star=True,
    ),
    treasure_card(
        11, "No.4", "马门溪龙", "Mamenchisaurus · Long-Neck Giant", "恐龙帝国展厅",
        "超级长脖子巨龙！体长可达约 <strong>35 米</strong>（相当于 3 辆大公交车首尾相连），光脖子就占了全身一半长度，原地不动就能吃到高处嫩叶。",
        "\"It was a gentle <strong>herbivore</strong> (植食恐龙) with a super long neck!\"",
        "🎯 <strong>现场观察任务：</strong>站到它的大腿旁边比一比，你的身高大概到它的哪个位置？<br><div class='ans-row'>答：<span class='sline' style='min-width:36mm;'></span></div>",
        accent="#B85D19",
    ),
    treasure_card(
        12, "No.5", "五彩冠龙", "Guanlong · Ancestor of T-Rex", "恐龙帝国展厅",
        "霸王龙家族的早期“老祖宗”！虽只有约 3 米长，却是最早的暴龙类成员之一。头顶长着一道精致的中空薄骨冠，像戴了一顶小皇冠。",
        "\"Guanlong means 'Crowned Dragon' — it wears a thin <strong>crown</strong> (皇冠)!\"",
        "🎯 <strong>现场观察任务：</strong>猜猜它头顶薄薄的“小皇冠”用来干嘛？（圈出答案）<br><div class='ans-row'>[ &nbsp;打架顶撞 &nbsp;/&nbsp; 耍帅吸引伙伴 &nbsp;]</div>",
        accent="#B85D19",
    ),
    treasure_card(
        13, "No.6", "天山哈密翼龙蛋", "3D Pterosaur Eggs", "恐龙帝国展厅",
        "世界极其罕见的 <strong>3D 立体保存</strong>翼龙蛋化石，科学家扫描还在里面看到了未出生的翼龙小宝宝！",
        "\"Fun fact: <strong>Pterosaurs</strong> (翼龙) are flying reptiles, NOT dinosaurs!\"",
        "🎯 <strong>现场观察任务：</strong>猜一猜，这些翼龙蛋是像鸡蛋的硬壳，还是像龟蛋的软壳？<br><div class='ans-row'>答：<span class='sline' style='min-width:34mm;'></span></div>",
        accent="#B85D19",
    ),
    treasure_card(
        14, "No.7", "埃氏马头骨", "Equus eisenmannae · Longest Skull", "哺乳新生展厅",
        "<strong>世界上已知个体最大、脸最长的马！</strong>光一个头骨长度就约 <strong>73 厘米</strong>，超长脸既方便嚼硬草，低头吃草时眼睛还能随时提防剑齿虎偷袭。",
        "\"Why the long face? This giant horse had the biggest <strong>skull</strong> (头骨)!\"",
        "🎯 <strong>现场观察任务：</strong>隔空用手掌比一比，它的头骨大概有你几个手掌长？<br><div class='ans-row'>答：<span class='sline'></span> 个手掌</div>",
        accent="#5B4B8A",
    ),
    treasure_card(
        15, "No.8", "猛犸象", "Mammoth · Ice Age Giant", "哺乳新生展厅",
        "冰河时代巨无霸！浑身披着厚厚长毛和厚脂肪御寒，耳朵比现代非洲象小（防止冻伤），弯曲大长牙平均可达约 <strong>2.5 米</strong>长！",
        "\"Mammoths used their curved <strong>tusks</strong> (长牙) to clear snow and find grass!\"",
        "🎯 <strong>现场观察任务：</strong>猜一猜，它在冰天雪地里除了吓退天敌，大长牙还能干嘛？<br><div class='ans-row'>答：<span class='sline' style='min-width:38mm;'></span></div>",
        accent="#5B4B8A",
    ),

    # ==================== P16: 恐龙三大时期 & 冷知识彩蛋 ====================
    a6_card(16, "ERA", "恐龙三大时期 & 冷知识", """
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

    # ==================== P17: 灭绝之殇留言 & 5句口语 ====================
    a6_card(17, "SPEAK", "给地球写句话 & 5句口语", """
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

    # ==================== P18: 探险家大挑战 ====================
    a6_card(18, "QUIZ", "探险家大挑战", """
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

    # ==================== P19: 手绘化石笔记 ====================
    a6_card(19, "DRAW", "探险家手绘笔记", """
      <div style="font-size:8.4pt; color:#4B5563; margin-bottom:2mm;">🎨 画下今天你最喜欢的化石或古生物：</div>
      <div class="sketch-frame"></div>
      <div class="field-row" style="margin-bottom:2mm;">中文名：<span class="line-fill"></span></div>
      <div class="field-row" style="margin-bottom:2mm;">英文名：<span class="line-fill"></span></div>
      <div class="field-row" style="margin-bottom:0;">喜欢原因：<span class="line-fill"></span></div>
    """, "#2C6E75", "手绘记录"),

    # ==================== P20: 通关认证奖状 ====================
    a6_card(20, "AWARD", "小小古生物学家认证", """
      <div class="cert-card">
        <div class="cert-head">🏆 通关认证证书 🏆</div>
        <div class="cert-body">
          兹证明小小探险家<br>
          <span class="cert-name"></span><br>
          顺利完成 <strong>2027 元旦中国古动物馆<br>（保定自然博物馆）</strong>科学寻宝之旅！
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
<title>2027 元旦保定亲子攻略 & 中国古动物馆 A6 活页探险本（A4 四拼一 · 大字完整版 20卡）</title>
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
    padding: 15.5mm 6mm 5.5mm 6mm; /* Top 15.5mm clear for 3D-printed A6 short-edge rings! */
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

  /* Vocab Cards (6 per A6 card = BIG & CRISP!) */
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

  /* Individual Treasure Cards (1 per A6 = spacious!) */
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

  /* Sketch */
  .sketch-frame {{
    border: 1.5px dashed #1E3A2F;
    border-radius: 8px;
    height: 76mm;
    background: #FCFBFA;
    margin-bottom: 3mm;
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
print("Generated V2 A6 binder PDF:", pdf_path, os.path.getsize(pdf_path), "bytes")
