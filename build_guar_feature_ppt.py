# -*- coding: utf-8 -*-
"""
Guar AI 內建功能介紹簡報 — 瑞士國際主義設計風格（Swiss International Typographic Style）
3~5 分鐘演講版（9 頁精華 + 講者備忘稿）
設計語彙：嚴謹非對稱網格、零圓角直角幾何、高對比字體層級、暖白紙張底色、極致黑與瑞士朱紅配色
"""

import os
import sys
import shutil
import tempfile
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

FONT_ZH = "Microsoft JhengHei"
FONT_EN = "Arial"

# 經典瑞士風格配色盤
C_BLACK = RGBColor(20, 20, 20)        # #141414 極致墨黑
C_DARK_GRAY = RGBColor(75, 75, 75)    # #4B4B4B 次要深灰
C_RULE = RGBColor(190, 188, 180)      # #BEBCB4 細網格線灰
C_RED = RGBColor(225, 37, 27)         # #E1251B 經典瑞士朱紅
C_PAPER = RGBColor(244, 243, 238)     # #F4F3EE 暖白紙色
C_WHITE = RGBColor(255, 255, 255)     # #FFFFFF 純白
C_STONE = RGBColor(232, 230, 222)     # #E8E6DE 暖石色區塊


def add_bg(slide, img_path):
    """加入滿版 16:9 瑞士風格背景"""
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0), Inches(0), width=SLIDE_W, height=SLIDE_H)
    else:
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = C_PAPER


def add_rect(slide, left, top, width, height, fill_rgb=None, line_rgb=None, line_pt=0.75):
    """加入銳利 90 度直角矩形（瑞士風格嚴禁圓角與陰影）"""
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    if fill_rgb is not None:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill_rgb
    else:
        sh.fill.background()
    if line_rgb is not None:
        sh.line.color.rgb = line_rgb
        sh.line.width = Pt(line_pt)
    else:
        sh.line.fill.background()
    return sh


def add_hline(slide, left, top, width, color=C_BLACK, thickness_pt=1.0):
    return add_rect(slide, left, top, width, Pt(thickness_pt), fill_rgb=color, line_rgb=None)


def add_vline(slide, left, top, height, color=C_RULE, thickness_pt=0.75):
    return add_rect(slide, left, top, Pt(thickness_pt), height, fill_rgb=color, line_rgb=None)


def add_text(slide, left, top, width, height, text="", font_size=14, bold=False,
             color=C_BLACK, align=PP_ALIGN.LEFT, line_spacing=1.22, font_name=FONT_ZH):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.02)
    tf.margin_right = Inches(0.02)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    r = p.add_run()
    r.text = text
    r.font.name = font_name
    r.font.size = Pt(font_size)
    r.font.bold = bold
    r.font.color.rgb = color
    return tb


def add_swiss_header(slide, index_str, category_str, title_str, subtitle_str, page_num):
    """瑞士風格頂部網格頁首：左側大編號 + 分類標籤 + 主標題 + 1.25pt 貫穿黑線"""
    add_rect(slide, Inches(0.65), Inches(0.46), Inches(0.14), Inches(0.14), fill_rgb=C_RED)
    add_text(slide, Inches(0.88), Inches(0.39), Inches(4.5), Inches(0.3),
             category_str, font_size=10.5, bold=True, color=C_RED, font_name=FONT_EN)

    add_text(slide, Inches(10.8), Inches(0.39), Inches(1.88), Inches(0.3),
             f"GUAR AI  —  {page_num:02d} / 10", font_size=10, bold=True, color=C_DARK_GRAY,
             align=PP_ALIGN.RIGHT, font_name=FONT_EN)

    add_text(slide, Inches(0.65), Inches(0.75), Inches(1.1), Inches(0.75),
             index_str, font_size=36, bold=True, color=C_RED, font_name=FONT_EN)
    add_text(slide, Inches(1.75), Inches(0.78), Inches(10.8), Inches(0.65),
             title_str, font_size=28, bold=True, color=C_BLACK)

    add_text(slide, Inches(1.75), Inches(1.38), Inches(10.8), Inches(0.35),
             subtitle_str, font_size=13.5, bold=False, color=C_DARK_GRAY)

    add_hline(slide, Inches(0.65), Inches(1.88), Inches(12.03), color=C_BLACK, thickness_pt=1.25)


def add_swiss_bullets(slide, left, top, width, height, items, font_size=13.5, space_after=11):
    """瑞士風格緊湊左對齊條列（朱紅/黑粗體小標 + 深灰說明）"""
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.02)
    tf.margin_right = Inches(0.02)
    for idx, (prefix, desc, is_red) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.28

        r0 = p.add_run()
        r0.text = f"■  {prefix}  "
        r0.font.name = FONT_ZH
        r0.font.size = Pt(font_size)
        r0.font.bold = True
        r0.font.color.rgb = C_RED if is_red else C_BLACK

        r1 = p.add_run()
        r1.text = desc
        r1.font.name = FONT_ZH
        r1.font.size = Pt(font_size)
        r1.font.bold = False
        r1.font.color.rgb = C_DARK_GRAY
    return tb


def set_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def build_swiss_presentation():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]

    bg_cover = "ppt_assets/swiss_cover.jpg"
    bg_content = "ppt_assets/swiss_content.jpg"
    bg_closing = "ppt_assets/swiss_closing.jpg"

    # =========================================================================
    # Slide 1: 封面（非對稱左對齊排版）
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    add_bg(s1, bg_cover)

    add_rect(s1, Inches(0.75), Inches(0.85), Inches(0.45), Inches(0.08), fill_rgb=C_RED)
    add_text(s1, Inches(0.75), Inches(1.05), Inches(7.5), Inches(0.35),
             "BUILT-IN FEATURES PRESENTATION  /  3–5 MIN",
             font_size=11, bold=True, color=C_RED, font_name=FONT_EN)

    add_text(s1, Inches(0.72), Inches(1.65), Inches(7.8), Inches(1.1),
             "Guar AI", font_size=64, bold=True, color=C_BLACK, font_name=FONT_EN)
    add_text(s1, Inches(0.75), Inches(2.85), Inches(7.8), Inches(0.85),
             "內建核心功能介紹", font_size=38, bold=True, color=C_BLACK)

    add_hline(s1, Inches(0.75), Inches(3.85), Inches(6.8), color=C_BLACK, thickness_pt=1.5)

    add_text(s1, Inches(0.75), Inches(4.1), Inches(6.9), Inches(0.95),
             "自然語言推理  ×  即時聯網搜尋  ×  網頁建構工坊\n雙向語音互動  ×  時間序列提問日曆  ×  多人即時協作",
             font_size=15, bold=False, color=C_DARK_GRAY, line_spacing=1.5)

    add_hline(s1, Inches(0.75), Inches(5.65), Inches(6.8), color=C_RULE, thickness_pt=0.75)
    add_text(s1, Inches(0.75), Inches(5.82), Inches(3.4), Inches(0.8),
             "AUTHOR\n國立南科實中 二年 2 班 吳奕璿", font_size=12, bold=True, color=C_BLACK, line_spacing=1.4)
    add_text(s1, Inches(4.25), Inches(5.82), Inches(3.3), Inches(0.8),
             "ADVISOR\n黃柏翔 老師", font_size=12, bold=True, color=C_BLACK, line_spacing=1.4)

    set_notes(s1, "【約 20 秒】各位評審老師、同學大家好，我是南科實中二年 2 班的吳奕璿。今天要在三到五分鐘內，為大家介紹我自主開發的「Guar AI」智慧助理平台的核心內建功能。")

    # =========================================================================
    # Slide 2: 六大內建功能總覽（嚴謹 3×2 網格矩陣）
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_bg(s2, bg_content)
    add_swiss_header(s2, "01", "SYSTEM OVERVIEW  /  系統總覽",
                     "六大內建核心功能矩陣",
                     "針對學生做專題、寫程式與小組協作的真實痛點，打造一站式整合平台", 2)

    grid_items = [
        ("01", "智慧推理 × 即時聯網", "串接 Gemini 4 Hydrogen 與四層容錯切換，結合即時搜尋接地，消弭 AI 幻覺。"),
        ("02", "網頁建構工坊", "自動萃取 HTML/CSS/JS，以 /sites/<id> 獨立分頁全螢幕運行，空間省 75%。"),
        ("03", "雙向語音 × 音樂視覺", "中文語音口說提問與濾除代碼純淨朗讀，搭配 Web Audio 頻譜與 Audio Ducking。"),
        ("04", "提問日曆 × 大卡片", "42 格時間序列日曆標記提問熱點，搭配寬幅大卡片與關鍵字即時高亮搜尋。"),
        ("05", "多人協作房間 PRJ", "輸入 8 碼房間碼即刻連線，1.5s 增量同步對話並內建團隊共用便條紙。"),
        ("06", "微服務 × 零信任穿透", "Flask Blueprints 前後端分離，整合 Cloudflare Tunnel 與 Render 雲端常駐。"),
    ]

    add_hline(s2, Inches(0.65), Inches(4.42), Inches(12.03), color=C_RULE, thickness_pt=0.75)
    add_vline(s2, Inches(4.66), Inches(2.15), Inches(4.75), color=C_RULE, thickness_pt=0.75)
    add_vline(s2, Inches(8.67), Inches(2.15), Inches(4.75), color=C_RULE, thickness_pt=0.75)

    for i, (num, title, desc) in enumerate(grid_items):
        col = i % 3
        row = i // 3
        x = Inches(0.65 + col * 4.01)
        y = Inches(2.18 + row * 2.42)
        add_rect(s2, x + Inches(0.2), y + Inches(0.1), Inches(0.35), Inches(0.05), fill_rgb=C_RED)
        add_text(s2, x + Inches(0.2), y + Inches(0.22), Inches(1.2), Inches(0.55),
                 num, font_size=26, bold=True, color=C_RED, font_name=FONT_EN)
        add_text(s2, x + Inches(0.2), y + Inches(0.82), Inches(3.6), Inches(0.42),
                 title, font_size=17, bold=True, color=C_BLACK)
        add_text(s2, x + Inches(0.2), y + Inches(1.28), Inches(3.6), Inches(0.9),
                 desc, font_size=13, bold=False, color=C_DARK_GRAY, line_spacing=1.35)

    set_notes(s2, "【約 30 秒】Guar AI 內建了六大核心模組：智慧推理與即時聯網、解耦式網頁工坊、雙向語音與音樂視覺化、時間序列提問日曆、多人協作房間，以及微服務穿透架構。接下來我將逐一展示設計細節與實測數據。")

    # =========================================================================
    # Slide 3: 功能 01 - 智慧推理 × 即時聯網搜尋接地
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_bg(s3, bg_content)
    add_swiss_header(s3, "02", "FEATURE 01  /  AI CORE & GROUNDING",
                     "智慧推理引擎 × 即時聯網搜尋接地",
                     "不只是對話機器人，更是具備最新時效事實依據與高可用性的研究助理", 3)

    add_vline(s3, Inches(8.1), Inches(2.15), Inches(4.75), color=C_BLACK, thickness_pt=1.0)

    add_text(s3, Inches(0.65), Inches(2.2), Inches(7.1), Inches(0.4),
             "CORE MECHANISMS  /  核心技術機制", font_size=12, bold=True, color=C_RED, font_name=FONT_EN)

    add_swiss_bullets(s3, Inches(0.65), Inches(2.75), Inches(7.15), Inches(4.1), [
        ("Gemini 4 Hydrogen 核心推論", "具備極低首字延遲與優異的繁體中文程式碼生成品質，適合邏輯推演與即時除錯。", True),
        ("四層模型自動容錯（Fallback List）", "依序於 4-hydrogen → 3.6-flash → 3.5-flash → 3.1-flash-lite 平滑切換，單一節點限流不中斷。", False),
        ("即時聯網搜尋接地（RAG Grounding）", "推論前先檢索外部網路最新事實並注入上下文，徹底解決知識截止日與 AI 幻覺問題。", True),
        ("結構化提示詞工程", "內建研究探究引導模板，協助高中生拆解實驗數據與撰寫程式邏輯。", False),
    ], font_size=14, space_after=16)

    add_rect(s3, Inches(8.4), Inches(2.2), Inches(4.28), Inches(2.2), fill_rgb=C_STONE)
    add_rect(s3, Inches(8.4), Inches(2.2), Inches(4.28), Inches(0.06), fill_rgb=C_RED)
    add_text(s3, Inches(8.65), Inches(2.4), Inches(3.8), Inches(0.32),
             "TIME-TO-FIRST-TOKEN (TTFT)", font_size=10.5, bold=True, color=C_DARK_GRAY, font_name=FONT_EN)
    add_text(s3, Inches(8.65), Inches(2.8), Inches(3.8), Inches(0.85),
             "< 600 ms", font_size=42, bold=True, color=C_BLACK, font_name=FONT_EN)
    add_text(s3, Inches(8.65), Inches(3.75), Inches(3.8), Inches(0.45),
             "Wi-Fi 區域網路與 Cloudflare 穿透實測平均首字延遲", font_size=12, color=C_DARK_GRAY)

    add_rect(s3, Inches(8.4), Inches(4.65), Inches(4.28), Inches(2.2), fill_rgb=C_BLACK)
    add_text(s3, Inches(8.65), Inches(4.85), Inches(3.8), Inches(0.32),
             "FOUR-TIER MODEL FALLBACK", font_size=10.5, bold=True, color=C_RED, font_name=FONT_EN)
    add_text(s3, Inches(8.65), Inches(5.25), Inches(3.8), Inches(0.75),
             "99.9%", font_size=42, bold=True, color=C_WHITE, font_name=FONT_EN)
    add_text(s3, Inches(8.65), Inches(6.12), Inches(3.8), Inches(0.5),
             "四層自動備援切換，確保課堂與專題討論服務不中斷", font_size=12, color=C_PAPER)

    set_notes(s3, "【約 30 秒】第一個功能是智慧推理與即時聯網。後端串接 Gemini 4 Hydrogen 並設計了四層模型容錯清單，確保任何時候都不會卡死；同時結合即時聯網搜尋接地，回答時事與最新資料都有憑有據，實測首字延遲低於 600 毫秒。")

    # =========================================================================
    # Slide 4: 功能 02 - 網頁建構工坊（流程三欄 + 對比數據表）
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_bg(s4, bg_content)
    add_swiss_header(s4, "03", "FEATURE 02  /  DECOUPLED WEB STUDIO",
                     "網頁建構工坊：解耦式「專屬網頁發布卡片」",
                     "徹底揚棄對話框內嵌窄小 iframe 的舊作法，一鍵生成可分享的全螢幕獨立網頁", 4)

    steps_s4 = [
        ("01 / 語義萃取", "後端以正規表示式即時攔截 AI 輸出的 HTML / CSS / JS 程式碼區塊，自動組裝為完整頁面。"),
        ("02 / 短網址持久化", "自動指派 8 碼唯一識別碼（如 site_2026..._04fb6629），存檔至伺服端 data/generated_sites/。"),
        ("03 / 獨立路由託管", "透過 /sites/<site_id> 靜態路由開頁，點擊按鈕即可在新分頁全螢幕、零樣式干擾運行。"),
    ]
    add_vline(s4, Inches(4.66), Inches(2.15), Inches(2.2), color=C_RULE, thickness_pt=0.75)
    add_vline(s4, Inches(8.67), Inches(2.15), Inches(2.2), color=C_RULE, thickness_pt=0.75)
    for i, (st_t, st_d) in enumerate(steps_s4):
        x = Inches(0.65 + i * 4.01)
        add_text(s4, x + Inches(0.15), Inches(2.22), Inches(3.6), Inches(0.42),
                 st_t, font_size=16, bold=True, color=C_RED if i == 2 else C_BLACK)
        add_text(s4, x + Inches(0.15), Inches(2.72), Inches(3.6), Inches(1.4),
                 st_d, font_size=13.2, color=C_DARK_GRAY, line_spacing=1.38)

    add_hline(s4, Inches(0.65), Inches(4.48), Inches(12.03), color=C_BLACK, thickness_pt=1.0)

    add_rect(s4, Inches(0.65), Inches(4.72), Inches(5.8), Inches(2.15), fill_rgb=C_STONE)
    add_text(s4, Inches(0.95), Inches(4.9), Inches(5.2), Inches(0.35),
             "BEFORE  /  傳統 AI 內嵌 IFRAME", font_size=11.5, bold=True, color=C_DARK_GRAY, font_name=FONT_EN)
    add_text(s4, Inches(0.95), Inches(5.32), Inches(5.2), Inches(1.3),
             "對話框垂直佔用超過 550 px，嚴重擠壓手機與電腦視野；受限於父層樣式束縛，按鈕常失效且無法直接分享 URL。",
             font_size=13.5, color=C_BLACK, line_spacing=1.42)

    add_rect(s4, Inches(6.65), Inches(4.72), Inches(6.03), Inches(2.15), fill_rgb=C_BLACK)
    add_rect(s4, Inches(6.65), Inches(4.72), Inches(0.12), Inches(2.15), fill_rgb=C_RED)
    add_text(s4, Inches(7.0), Inches(4.9), Inches(5.4), Inches(0.35),
             "AFTER  /  GUAR AI 專屬網頁發布卡片", font_size=11.5, bold=True, color=C_RED, font_name=FONT_EN)
    add_text(s4, Inches(7.0), Inches(5.32), Inches(2.6), Inches(0.75),
             "-75%", font_size=38, bold=True, color=C_WHITE, font_name=FONT_EN)
    add_text(s4, Inches(9.65), Inches(5.32), Inches(2.8), Inches(0.75),
             "4.1 ms", font_size=38, bold=True, color=C_RED, font_name=FONT_EN)
    add_text(s4, Inches(7.0), Inches(6.15), Inches(5.4), Inches(0.55),
             "垂直高度降至 140px，並支援全螢幕新分頁與跨裝置網址分享", font_size=12.5, color=C_PAPER)

    set_notes(s4, "【約 35 秒】第二個功能是突破性的網頁建構工坊。傳統 AI 直接將網頁塞在 iframe 裡，佔據 550 像素高度又容易卡死。Guar AI 自動萃取程式碼並掛載為獨立靜態路由，對話框只留下一張發布卡片，空間節省 75%，開頁僅需 4.1 毫秒，還能一鍵分享網址給組員測試。")

    # =========================================================================
    # Slide 5: 功能 03 - 雙向語音互動 × 音樂視覺化
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_bg(s5, bg_content)
    add_swiss_header(s5, "04", "FEATURE 03  /  MULTIMODAL VOICE & AUDIO",
                     "雙向語音互動 × Web Audio 音樂視覺化",
                     "解放鍵盤與螢幕限制，打造流暢的中文語音閉環與不搶音的專注聽覺體驗", 5)

    add_vline(s5, Inches(6.66), Inches(2.15), Inches(4.75), color=C_BLACK, thickness_pt=1.0)

    add_text(s5, Inches(0.65), Inches(2.22), Inches(5.7), Inches(0.4),
             "VOICE LOOP  /  零延遲雙向語音", font_size=12, bold=True, color=C_RED, font_name=FONT_EN)
    add_swiss_bullets(s5, Inches(0.65), Inches(2.75), Inches(5.75), Inches(4.1), [
        ("一鍵中文口說輸入 (STT)", "整合瀏覽器原生 Web Speech API，手機或筆電點擊麥克風即可直接口說提問。", True),
        ("濾除代碼純淨朗讀 (TTS)", "朗讀前透過自研函式濾除 Markdown 符號與程式碼區塊，只唸出核心解釋文字。", False),
        ("無障礙學習體驗", "整理筆記或進行實驗操作時，用聽的就能吸收 AI 重點回覆。", False),
    ], font_size=14, space_after=16)

    add_text(s5, Inches(6.95), Inches(2.22), Inches(5.7), Inches(0.4),
             "AUDIO ENGINE  /  頻譜視覺化與閃避調度", font_size=12, bold=True, color=C_RED, font_name=FONT_EN)
    add_swiss_bullets(s5, Inches(6.95), Inches(2.75), Inches(5.7), Inches(2.0), [
        ("Web Audio 即時頻譜", "透過 AnalyserNode 分析音訊頻率，在側邊欄 Canvas 繪製跳動光效。", False),
        ("解決 AudioContext 破音衝突", "內建音訊調度器，解決背景音樂與 TTS 朗讀同時輸出搶音破音的問題。", True),
    ], font_size=14, space_after=12)

    add_rect(s5, Inches(6.95), Inches(4.85), Inches(5.73), Inches(2.02), fill_rgb=C_RED)
    add_text(s5, Inches(7.25), Inches(5.05), Inches(5.1), Inches(0.35),
             "AUDIO DUCKING  /  智慧音訊閃避", font_size=11, bold=True, color=C_WHITE, font_name=FONT_EN)
    add_text(s5, Inches(7.25), Inches(5.42), Inches(2.1), Inches(0.75),
             "15%", font_size=40, bold=True, color=C_WHITE, font_name=FONT_EN)
    add_text(s5, Inches(8.9), Inches(5.48), Inches(3.55), Inches(1.15),
             "AI 開始朗讀時，背景音樂自動平滑壓低至 15% 音量；朗讀完畢自動淡入恢復。",
             font_size=13.5, bold=False, color=C_WHITE, line_spacing=1.35)

    set_notes(s5, "【約 30 秒】第三個功能是雙向語音互動與音樂視覺化。你可以直接開口用中文提問，AI 朗讀回答時會自動過濾掉程式碼與符號，只唸出真正重點。同時側邊欄內建放鬆音樂與即時頻譜，我們實作了 Audio Ducking 調度機制，AI 一說話音樂就自動降到 15%，朗讀結束再平滑恢復。")

    # =========================================================================
    # Slide 6: 功能 04 - 提問日曆 × 大卡片歷史檢索
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_bg(s6, bg_content)
    add_swiss_header(s6, "05", "FEATURE 04  /  TEMPORAL CALENDAR & CARDS",
                     "時間序列提問日曆 × 大卡片化歷史檢索",
                     "從認知負荷理論出發，以「時間維度」與「寬幅資訊卡」重構對話回溯體驗", 6)

    cols_s6 = [
        ("01", "42 格視覺化提問日曆", [
            ("ISO 時間戳記索引", "重構 LocalStorage 儲存結構，為每筆對話建立精確日期標籤。", True),
            ("熱點圓點與次數徽章", "月曆格子直接標記提問熱點與當日提問次數，學習軌跡一目了然。", False),
            ("一鍵展開脈絡跳轉", "點選「上週五」的日期即可展開當日提問摘要並無縫切換回去。", False),
        ]),
        ("02", "寬幅大卡片化側邊欄", [
            ("告別標題暴力截斷", "拓寬側邊欄空間，以清晰直角卡片完整呈現每一次對話主題。", False),
            ("高辨識度資訊層級", "每張卡片清楚展示標題、最後更新時間與訊息計數徽章。", True),
            ("降低外在認知負荷", "符合 Sweller 認知負荷理論，把大腦能量留給思考而非找紀錄。", False),
        ]),
        ("03", "關鍵字即時高亮搜尋", [
            ("毫秒級本機即時過濾", "輸入關鍵字（如物理、Python），即時篩選所有符合的對話卡片。", True),
            ("匹配詞彙自動高亮", "自動標亮符合的關鍵詞，迅速定位過去的靈感與除錯過程。", False),
            ("離線可用零伺服器負載", "完全於前端客戶端運算，無網路延遲即可完成大量歷史檢索。", False),
        ]),
    ]

    add_vline(s6, Inches(4.66), Inches(2.15), Inches(4.75), color=C_RULE, thickness_pt=0.75)
    add_vline(s6, Inches(8.67), Inches(2.15), Inches(4.75), color=C_RULE, thickness_pt=0.75)

    for idx, (num, title, items) in enumerate(cols_s6):
        x = Inches(0.65 + idx * 4.01)
        add_text(s6, x + Inches(0.15), Inches(2.2), Inches(1.2), Inches(0.45),
                 num, font_size=24, bold=True, color=C_RED, font_name=FONT_EN)
        add_text(s6, x + Inches(0.15), Inches(2.68), Inches(3.65), Inches(0.45),
                 title, font_size=17, bold=True, color=C_BLACK)
        add_hline(s6, x + Inches(0.15), Inches(3.22), Inches(3.55), color=C_BLACK, thickness_pt=0.75)
        add_swiss_bullets(s6, x + Inches(0.15), Inches(3.45), Inches(3.65), Inches(3.4),
                          items, font_size=13.2, space_after=14)

    set_notes(s6, "【約 30 秒】第四個功能是時間序列提問日曆與大卡片化檢索。一般 AI 工具的歷史清單又窄又容易截斷標題，累積幾十條就很難回溯。因此我設計了 42 格視覺化提問日曆，點擊日期上的圓點就能快速展開當天的提問摘要，搭配寬幅大卡片與關鍵字即時高亮搜尋，大幅降低尋找歷史資料的認知負擔。")

    # =========================================================================
    # Slide 7: 功能 05 - 多人即時協作房間 (PRJ-XXXX)
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_bg(s7, bg_content)
    add_swiss_header(s7, "06", "FEATURE 05  /  COLLABORATIVE STUDIO",
                     "多人即時協作房間（PRJ-XXXX）",
                     "打破單人帳號孤島對話限制，讓小組同學在同一個 AI 畫面上即時同步共創", 7)

    add_rect(s7, Inches(0.65), Inches(2.2), Inches(4.35), Inches(4.65), fill_rgb=C_BLACK)
    add_rect(s7, Inches(0.65), Inches(2.2), Inches(4.35), Inches(0.08), fill_rgb=C_RED)
    add_text(s7, Inches(0.95), Inches(2.48), Inches(3.75), Inches(0.35),
             "ROOM INVITE CODE", font_size=11, bold=True, color=C_RED, font_name=FONT_EN)
    add_text(s7, Inches(0.95), Inches(2.92), Inches(3.75), Inches(0.75),
             "PRJ-WF5W", font_size=36, bold=True, color=C_WHITE, font_name=FONT_EN)
    add_hline(s7, Inches(0.95), Inches(3.78), Inches(3.75), color=C_DARK_GRAY, thickness_pt=0.75)
    add_text(s7, Inches(0.95), Inches(4.02), Inches(3.75), Inches(2.5),
             "■ 一鍵生成 8 碼協同代碼\n組員輸入即可加入專案室，免繁瑣帳號設定。\n\n■ 自動色彩與在線標記\n系統即時辨識每位成員的發言與在線狀態。",
             font_size=13.5, color=C_PAPER, line_spacing=1.45)

    add_text(s7, Inches(5.35), Inches(2.22), Inches(7.3), Inches(0.4),
             "REAL-TIME SYNC & CONCURRENCY  /  同步與併發安全", font_size=12, bold=True, color=C_RED, font_name=FONT_EN)

    add_swiss_bullets(s7, Inches(5.35), Inches(2.75), Inches(7.3), Inches(2.65), [
        ("1.5 秒增量長輪詢廣播", "任一組員向 AI 提問或取得回答，全體成員畫面於 1.5 秒內即時同步更新。", True),
        ("團隊共用便條紙 (Shared Notes)", "對話旁內建即時共享筆記區，方便小組彙整實驗步驟、待辦事項與草稿。", False),
        ("Threading Lock 互斥鎖防撞", "後端針對多人同時寫入 JSON 的競爭條件（Race Condition）引入原子鎖保護。", True),
    ], font_size=14, space_after=14)

    add_rect(s7, Inches(5.35), Inches(5.62), Inches(7.33), Inches(1.23), fill_rgb=C_STONE)
    add_rect(s7, Inches(5.35), Inches(5.62), Inches(0.1), Inches(1.23), fill_rgb=C_RED)
    add_text(s7, Inches(5.65), Inches(5.78), Inches(2.2), Inches(0.85),
             "100%", font_size=38, bold=True, color=C_RED, font_name=FONT_EN)
    add_text(s7, Inches(7.55), Inches(5.84), Inches(4.9), Inches(0.8),
             "5 位組員同時在線輪詢與編輯共享便條紙，\n後端 JSON 檔案寫入成功率 100%，零資料毀損。",
             font_size=13.5, bold=True, color=C_BLACK, line_spacing=1.35)

    set_notes(s7, "【約 35 秒】第五個功能是專為高中專題分組打造的「多人即時協作房間」。組長一鍵生成 8 碼房間碼，組員輸入就能進入同一個 AI 對話室，所有提問和回答都會在 1.5 秒內即時同步，旁邊還有共用便條紙可以共同編輯。後端加上 Threading Lock 互斥鎖，5 人同時寫入實測成功率達到 100%。")

    # =========================================================================
    # Slide 8: 系統架構與實測指標（瑞士風格表格化呈現）
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_bg(s8, bg_content)
    add_swiss_header(s8, "07", "ARCHITECTURE & BENCHMARKS",
                     "前後端分離微服務架構 × 關鍵實測表現",
                     "嚴謹工程分層設計與零信任公網穿透，兼顧安全隱私、低延遲與全天候可用性", 8)

    add_vline(s8, Inches(6.66), Inches(2.15), Inches(2.45), color=C_RULE, thickness_pt=0.75)

    add_text(s8, Inches(0.65), Inches(2.2), Inches(5.7), Inches(0.35),
             "FRONTEND  /  純原生無依賴 SPA", font_size=12, bold=True, color=C_RED, font_name=FONT_EN)
    add_text(s8, Inches(0.65), Inches(2.62), Inches(5.75), Inches(1.85),
             "• 採用 Vanilla JS (ES6+) / HTML5 / CSS3，零編譯等待極速載入\n• 負責畫面動效、Web Speech 語音、Web Audio 頻譜與日曆快取\n• 前端不存放任何敏感 API Key，徹底杜絕金鑰外洩風險",
             font_size=13.5, color=C_BLACK, line_spacing=1.45)

    add_text(s8, Inches(6.95), Inches(2.2), Inches(5.7), Inches(0.35),
             "BACKEND & DEPLOY  /  Flask 微服務與穿透", font_size=12, bold=True, color=C_RED, font_name=FONT_EN)
    add_text(s8, Inches(6.95), Inches(2.62), Inches(5.75), Inches(1.85),
             "• Flask Blueprints 解耦對話、協作、站點託管與系統監控模組\n• Cloudflare Quick Tunnel (TLS 1.3) 突破校園內網無固定 IP 限制\n• 支援 Render 雲端 24 小時在線與一鍵靜默自動化啟動腳本",
             font_size=13.5, color=C_BLACK, line_spacing=1.45)

    add_hline(s8, Inches(0.65), Inches(4.72), Inches(12.03), color=C_BLACK, thickness_pt=1.0)

    kpis = [
        ("< 600 ms", "GEMINI 首字生成延遲"),
        ("4.1 ms", "獨立網頁開頁延遲"),
        ("75%", "對話框垂直空間節省"),
        ("100%", "多人併發寫入成功率"),
    ]
    for i, (val, lbl) in enumerate(kpis):
        x = Inches(0.65 + i * 3.01)
        if i > 0:
            add_vline(s8, x, Inches(4.92), Inches(1.95), color=C_RULE, thickness_pt=0.75)
        add_rect(s8, x + Inches(0.15), Inches(5.02), Inches(0.35), Inches(0.06), fill_rgb=C_RED)
        add_text(s8, x + Inches(0.15), Inches(5.2), Inches(2.7), Inches(0.8),
                 val, font_size=34, bold=True, color=C_BLACK, font_name=FONT_EN)
        add_text(s8, x + Inches(0.15), Inches(6.05), Inches(2.7), Inches(0.55),
                 lbl, font_size=13, bold=True, color=C_DARK_GRAY)

    set_notes(s8, "【約 25 秒】在整體架構上，前端採用純原生 JavaScript 達成極速載入與金鑰隔離；後端透過 Flask Blueprints 拆分微服務，並整合 Cloudflare Tunnel 與 Render 雲端常駐。實測達到首字延遲小於 600 毫秒、開頁僅 4.1 毫秒、空間節省 75% 以及多人寫入 100% 成功的表現。")

    # =========================================================================
    # Slide 9: 系統架構拓撲圖（嵌入小論文原版架構圖，維持瑞士風格網格）
    # =========================================================================
    s_arch = prs.slides.add_slide(blank)
    add_bg(s_arch, bg_content)
    add_swiss_header(s_arch, "08", "SYSTEM TOPOLOGY  /  系統架構圖",
                     "Guar AI 前後端解耦與微服務架構拓撲圖",
                     "完整呈現前端客戶端、安全穿透層、Flask 微服務核心與外部依賴資料流", 9)

    add_vline(s_arch, Inches(5.35), Inches(2.15), Inches(4.85), color=C_BLACK, thickness_pt=1.0)

    add_text(s_arch, Inches(0.65), Inches(2.22), Inches(4.4), Inches(0.4),
             "FOUR-LAYER ARCHITECTURE  /  四層解耦", font_size=11.5, bold=True, color=C_RED, font_name=FONT_EN)

    add_swiss_bullets(s_arch, Inches(0.65), Inches(2.75), Inches(4.45), Inches(4.2), [
        ("01 前端客戶端", "SPA 介面渲染、語音引擎、Web Audio 頻譜、提問日曆與 1.5s 同步輪詢器。", True),
        ("02 通訊與安全穿透層", "本機 127.0.0.1:5000 結合 Cloudflare Quick Tunnel (TLS 1.3 HTTPS)。", False),
        ("03 後端微服務核心", "Flask 應用工廠拆分 /api/chat、/api/collab/*、/sites/<id> 與系統監控路由。", True),
        ("04 外部依賴與持久層", "串接 Gemini 4 Hydrogen API、即時聯網搜尋及 data/ JSON 與靜態站點存儲。", False),
    ], font_size=13.2, space_after=15)

    # 右側放置小論文原版架構圖（白底黑框，維持原圖比例置中）
    arch_img = "architecture_diagram.png"
    add_rect(s_arch, Inches(5.65), Inches(2.15), Inches(7.03), Inches(4.85),
             fill_rgb=C_WHITE, line_rgb=C_BLACK, line_pt=1.0)
    if os.path.exists(arch_img):
        img_h = Inches(4.55)
        img_w = Inches(4.55 * 645 / 603)
        img_x = Inches(5.65) + (Inches(7.03) - img_w) / 2
        img_y = Inches(2.15) + (Inches(4.85) - img_h) / 2
        s_arch.shapes.add_picture(arch_img, img_x, img_y, width=img_w, height=img_h)

    set_notes(s_arch, "【約 25 秒】這張是我們在小論文中繪製的完整系統架構拓撲圖。可以看到由上而下分為四層：最上層是純原生前端客戶端，透過 Cloudflare TLS 1.3 安全隧道連接到後端的 Flask 應用工廠，再由四個獨立藍圖路由分別對接 Gemini 4 Hydrogen、即時聯網搜尋與本地資料持久層。")

    # =========================================================================
    # Slide 10: 結語頁（配合左右分割的瑞士黑白紅背景）
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_bg(s9, bg_closing)

    add_text(s9, Inches(0.75), Inches(1.75), Inches(5.2), Inches(0.4),
             "THANK YOU  /  10", font_size=12, bold=True, color=C_RED, font_name=FONT_EN)
    add_text(s9, Inches(0.75), Inches(2.3), Inches(5.4), Inches(1.8),
             "感謝聆聽\n歡迎提問交流", font_size=46, bold=True, color=C_WHITE, line_spacing=1.18)
    add_hline(s9, Inches(0.75), Inches(4.45), Inches(3.2), color=C_RED, thickness_pt=2.0)
    add_text(s9, Inches(0.75), Inches(4.75), Inches(5.3), Inches(0.95),
             "從學生真實痛點出發，\n以全端架構與人機協同實踐創意。",
             font_size=15, color=C_PAPER, line_spacing=1.45)

    add_text(s9, Inches(7.35), Inches(2.15), Inches(5.2), Inches(0.4),
             "LIVE DEMONSTRATION", font_size=12, bold=True, color=C_RED, font_name=FONT_EN)
    add_text(s9, Inches(7.35), Inches(2.62), Inches(5.2), Inches(0.65),
             "現場實機操作體驗", font_size=26, bold=True, color=C_BLACK)
    add_hline(s9, Inches(7.35), Inches(3.35), Inches(4.8), color=C_BLACK, thickness_pt=1.0)
    add_text(s9, Inches(7.35), Inches(3.6), Inches(5.1), Inches(1.5),
             "• 即時聯網搜尋與 Gemini 4 Hydrogen 推論\n• 一鍵生成獨立全螢幕網頁發布卡片\n• 中文雙向語音互動 & PRJ-XXXX 協作房間",
             font_size=14, color=C_DARK_GRAY, line_spacing=1.55)

    add_text(s9, Inches(7.35), Inches(5.55), Inches(5.1), Inches(0.85),
             "國立南科國際實驗高級中學  二年 2 班  吳奕璿\n指導老師：黃柏翔 老師",
             font_size=13, bold=True, color=C_BLACK, line_spacing=1.45)

    set_notes(s9, "【約 20 秒】以上就是 Guar AI 內建核心功能的完整介紹。從日常學習與專題討論的痛點出發，我透過全端架構把想法落地為這套系統。接下來非常歡迎各位老師與同學提問，或現場實際體驗看看，謝謝大家！")

    out_name = "Guar_AI_內建功能介紹_吳奕璿.pptx"
    # 先寫到暫存資料夾，避免專案根目錄的舊檔被 OneDrive／預覽程式鎖住而寫入失敗
    out_path = os.path.join(tempfile.gettempdir(), out_name)
    prs.save(out_path)
    print(f"✅ 瑞士風格簡報生成成功: {out_path}")

    desktop_dir = os.path.join(os.environ.get("USERPROFILE", ""), "OneDrive", "桌面")
    if os.path.exists(desktop_dir):
        dst = os.path.join(desktop_dir, out_name)
        shutil.copy2(out_path, dst)
        print(f"✅ 已同步至桌面: {dst}")


if __name__ == "__main__":
    build_swiss_presentation()
