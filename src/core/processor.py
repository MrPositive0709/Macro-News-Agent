from google import genai
import os
import time

class MacroProcessor:
    def __init__(self, api_key):
        self.client = genai.Client(api_key=api_key)
        self.working_model = None

    def find_working_model(self):
        """
        Dynamically finds the best model that supports generate_content.
        """
        if self.working_model:
            return self.working_model
            
        print("Scanning for a working model in your account...")
        try:
            # Get list of all models
            available_models = self.client.models.list()
            
            # Filter models that support generate_content
            # We look for models with 'generateContent' in supported_actions
            # and avoid specialized ones like 'interactions' or 'audio' if possible first.
            
            # Priortize Flash and then others
            compat_models = []
            for m in available_models:
                if 'generateContent' in m.supported_actions:
                    compat_models.append(m.name)
            
            # Selection priority: Flash -> Pro -> others
            # But in 2026, let's just pick the first one that works
            if compat_models:
                # Try to pick a 'flash' one first as it's cheaper/faster
                flash_models = [name for name in compat_models if 'flash' in name.lower()]
                if flash_models:
                    self.working_model = flash_models[0]
                else:
                    self.working_model = compat_models[0]
                
                print(f"Selected working model: {self.working_model}")
                return self.working_model
        except Exception as e:
            print(f"Error scanning models: {e}")
        
        return "gemini-2.0-flash" # Absolute fallback

    def summarize_news(self, news_list):
        model_id = self.find_working_model()
        
        prompt = f"""
        Bạn là một chuyên gia phân tích kinh tế vĩ mô cấp cao. 
        Dưới đây là danh sách các tin tức kinh tế mới nhất từ Mỹ và Việt Nam:
        {news_list}
        
        Nhiệm vụ của bạn:
        1. Tóm tắt ngắn gọn từng tin (1-2 câu).
        2. Đưa ra nhận định cơ bản về tác động.
        3. Phân loại tác động đến các dạng tài sản: Risk-on (Cổ phiếu, Crypto) và Risk-off (Vàng, USD, Trái phiếu).
        4. Đánh giá tác động trong Ngắn hạn (Short-term), Trung hạn (Mid-term), và Dài hạn (Long-term).
        
        Yêu cầu định dạng:
        - Sử dụng tiếng Việt chuyên nghiệp.
        - Trình bày rõ ràng bằng Bullet points.
        """
        
        try:
            response = self.client.models.generate_content(
                model=model_id,
                contents=prompt
            )
            return response.text
        except Exception as e:
            return f"Lỗi AI ({model_id}): {e}"

    def deep_analyze(self, news_item):
        model_id = self.find_working_model()
        prompt = f"Phân tích chuyên sâu tin tức sau: {news_item}"
        try:
            response = self.client.models.generate_content(model=model_id, contents=prompt)
            return response.text
        except:
            return "Lỗi trong quá trình phân tích chuyên sâu."
