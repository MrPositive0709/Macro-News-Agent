import sys
import os
from datetime import datetime
import urllib.parse
import json

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.scrapers.vn_news import CafeFScraper
from src.scrapers.us_calendar import ForexFactoryScraper
from src.scrapers.global_news import GlobalNewsScraper
from src.core.processor import MacroProcessor
from src.core.mailer import MacroMailer
import config

def format_card(title, summary, analysis, source, link=None, impact_color="#3498db"):
    """
    Tạo card HTML Dark Mode với nội dung phân tích chi tiết.
    """
    text_color = "#000000" if impact_color == "#fffa65" else "#ffffff"
    
    # Prompt cho ChatGPT - Bao gồm cả phần tóm tắt và phân tích đã có để GPT khai thác sâu hơn
    prompt_text = f"Phân tích chuyên sâu tin: {title}. Tóm tắt: {summary}. Tác động: {analysis}."
    encoded_prompt = urllib.parse.quote(prompt_text)
    chatgpt_link = f"https://chatgpt.com/?q={encoded_prompt}"
    
    source_link = link if link and link != "None" else "#"
    bg_color = "#1e272e"
    
    return f"""
    <div style="background: {bg_color}; border-radius: 16px; padding: 30px; margin-bottom: 30px; border: 1px solid #3d3d3d; border-top: 6px solid {impact_color}; box-shadow: 0 15px 30px rgba(0,0,0,0.4);">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
            <span style="font-size: 0.9em; color: #9da5b1; text-transform: uppercase; letter-spacing: 1.5px; font-weight: bold;">{source}</span>
            <span style="background: {impact_color}; width: 14px; height: 14px; border-radius: 50%;"></span>
        </div>
        
        <h3 style="margin: 0 0 20px 0; color: #ffffff; font-size: 1.5em; line-height: 1.4;">{title}</h3>
        
        <div style="margin-bottom: 20px;">
            <div style="color: #9da5b1; font-size: 0.85em; font-weight: bold; text-transform: uppercase; margin-bottom: 5px;">📍 Tóm tắt:</div>
            <div style="color: #d1d8e0; font-size: 1.1em; line-height: 1.6;">{summary}</div>
        </div>

        <div style="margin-bottom: 25px; padding: 15px; background: rgba(255,255,255,0.05); border-radius: 10px; border-left: 3px solid {impact_color};">
            <div style="color: {impact_color}; font-size: 0.85em; font-weight: bold; text-transform: uppercase; margin-bottom: 5px;">⚡ Tác động thực tế:</div>
            <div style="color: #ffffff; font-size: 1.1em; line-height: 1.6; font-style: italic;">{analysis}</div>
        </div>
        
        <div style="display: flex; gap: 15px;">
            <a href="{source_link}" target="_blank" style="color: #48c78e; text-decoration: none; font-size: 1em; font-weight: bold; border: 2px solid #48c78e; padding: 10px 20px; border-radius: 10px;">🔗 Nguồn</a>
            <a href="{chatgpt_link}" target="_blank" style="background: {impact_color}; color: {text_color}; text-decoration: none; font-size: 1em; font-weight: bold; padding: 10px 25px; border-radius: 10px; box-shadow: 0 6px 15px rgba(0,0,0,0.3);">🚀 Phân tích sâu (GPT)</a>
        </div>
    </div>
    """

def main():
    print(f"--- Macro Agent (Ultra Insights v15.0) Started at {datetime.now()} ---")
    
    # 1. Fetch Data
    print("Fetching news data...")
    vn_news = CafeFScraper().get_latest_news(limit=5)
    us_events = ForexFactoryScraper().get_high_impact_news()
    global_news = GlobalNewsScraper().get_global_news(limit=5)
    
    all_data = {
        "vn": [{"title": i['title'], "link": i['link']} for i in vn_news],
        "us": [{"title": i['event'], "link": "ForexFactory"} for i in us_events],
        "global": [{"title": i['title'], "link": i['link']} for i in global_news]
    }
    
    # 2. AI Analysis
    print("Analyzing with AI (Deep mode)...")
    processor = MacroProcessor(config.GEMINI_API_KEY)
    
    prompt = f"""
    Hãy đóng vai chuyên gia kinh tế vĩ mô. Phân tích danh sách tin này và trả về kết quả dưới định dạng JSON (chỉ trả về JSON) theo cấu trúc:
    [
      {{
        "title": "tiêu đề", 
        "summary": "tóm tắt ngắn gọn sự việc (1 câu)", 
        "analysis": "phân tích tác động CỤ THỂ và THỰC TẾ (1-2 câu). Ví dụ thay vì nói 'người tiêu dùng bị ảnh hưởng' hãy nói 'người tiêu dùng phải trả thêm phí khi mua sắm online vì thuế tăng'",
        "link": "giữ nguyên link gốc", 
        "type": "vn/us/global", 
        "impact": "high/medium/low"
      }}
    ]
    Dữ liệu: {json.dumps(all_data, ensure_ascii=False)}
    """
    
    try:
        model_id = processor.find_working_model()
        raw_response = processor.client.models.generate_content(model=model_id, contents=prompt).text
        raw_json = raw_response.replace('```json', '').replace('```', '').strip()
        analysis_data = json.loads(raw_json)
    except Exception as e:
        print(f"AI JSON Error: {e}")
        analysis_data = []

    # 3. Build HTML
    cards_html = []
    for item in analysis_data:
        color = "#ff4d4d" if item['impact'] == 'high' else ("#fffa65" if item['impact'] == 'medium' else "#34e7e4")
        source_label = "🇻🇳 VIỆT NAM" if item['type'] == 'vn' else ("🇺🇸 HOA KỲ" if item['type'] == 'us' else "🌍 QUỐC TẾ")
        # Sử dụng thuộc tính "analysis" mới cho phần tác động cụ thể
        cards_html.append(format_card(item['title'], item['summary'], item.get('analysis', 'Đang cập nhật...'), source_label, link=item.get('link'), impact_color=color))

    full_html = f"""
    <html>
    <head><meta charset="UTF-8"></head>
    <body style="background-color: #0f141a; padding: 40px 20px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color: #ffffff;">
        <div style="max-width: 850px; margin: auto;">
            <div style="text-align: left; padding-bottom: 40px; border-bottom: 2px solid #2d3436; margin-bottom: 50px;">
                <h1 style="color: #ffffff; margin: 0; font-size: 3em; letter-spacing: -1px;">MACRO <span style="color: #0fbcf9;">INSIGHTS</span></h1>
                <p style="color: #808e9b; margin-top: 15px; font-size: 1.2em;">Báo cáo phân tích chuyên sâu v15.0 • {datetime.now().strftime('%d %B, %Y')}</p>
            </div>
            
            {''.join(cards_html)}
            
            <div style="text-align: center; padding: 40px; color: #485460; font-size: 0.9em; border-top: 1px solid #2d3436;">
                Generated by Macro Agent Intelligence. All rights reserved.
            </div>
        </div>
    </body>
    </html>
    """

    # 4. Send Email to all recipients
    if config.SENDER_EMAIL != "your-email@gmail.com" and config.APP_PASSWORD != "your-app-password":
        mailer = MacroMailer(config.SENDER_EMAIL, config.APP_PASSWORD, config.RECIPIENT_EMAILS[0])
        for recipient in config.RECIPIENT_EMAILS:
            print(f"Sending Ultra Insights report to {recipient}...")
            mailer.recipient_email = recipient
            mailer.send_report(f"📊 Macro Ultra Insights v16.0 - {datetime.now().strftime('%d/%m')}", full_html)
        print("Done!")
    else:
        print("Email configuration missing. Printing summary instead.")

if __name__ == "__main__":
    main()
