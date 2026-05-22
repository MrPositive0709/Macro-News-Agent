# Kế hoạch xây dựng Agent Tổng hợp Tin tức Kinh tế Vĩ mô

Tài liệu này hướng dẫn các bước chi tiết để xây dựng một AI Agent tự động cập nhật, phân tích và tóm tắt tin tức kinh tế vĩ mô hàng ngày.

## 1. Xác định Mục tiêu & Phạm vi
- [ ] **Xác định các chỉ số quan trọng:** GDP, CPI (Lạm phát), Lãi suất (Fed, ECB, SBV), Tỷ lệ thất nghiệp, PMI, Bảng lương phi nông nghiệp (NFP).
- [ ] **Xác định thị trường mục tiêu:** Mỹ, EU, Trung Quốc, Việt Nam hoặc Toàn cầu.
- [ ] **Lựa chọn phong cách báo cáo:** Ngắn gọn (Bullet points) hay Phân tích chuyên sâu (Deep dive).

## 2. Lựa chọn Nguồn Dữ liệu (Data Sources)
- [ ] **Nguồn tin tức:**
    - Reuters (Business/Economy)
    - Bloomberg
    - Investing.com
    - Financial Times
- [ ] **Dữ liệu thô từ các tổ chức:**
    - FRED (Federal Reserve Economic Data)
    - World Bank / IMF
    - Lịch kinh tế (Economic Calendar) của Forexfactory hoặc TradingView.

## 3. Thiết kế Hệ thống Thu thập (Data Acquisition)
- [ ] **Kết nối API:** Đăng ký API Key cho các dịch vụ (FRED API, NewsAPI, Alpha Vantage).
- [ ] **Web Scraping:** Xây dựng công cụ cào dữ liệu từ các trang báo kinh tế bằng Python (BeautifulSoup, Scrapy, hoặc Playwright).
- [ ] **RSS Feeds:** Tận dụng RSS để lấy tin nhanh nhất mà không cần cào toàn bộ trang web.

## 4. Xây dựng "Bộ não" Phân tích (AI Engine)
- [ ] **Lựa chọn Mô hình ngôn ngữ (LLM):** Sử dụng GPT-4o, Claude 3.5 Sonnet hoặc Gemini 1.5 Pro.
- [ ] **Thiết kế Prompt Engineering:**
    - Cung cấp bối cảnh kinh tế.
    - Yêu cầu AI tóm tắt 3 ý chính của mỗi tin.
    - Yêu cầu AI đánh giá mức độ ảnh hưởng (Tích cực/Tiêu cực/Trung lập).
- [ ] **Xử lý ngôn ngữ:** Dịch thuật tự động nếu nguồn tin tiếng Anh và cần báo cáo tiếng Việt.

## 5. Kênh Giao diện & Phân phối (Output)
- [ ] **Telegram/Discord Bot:** Nhận tin nhắn thông báo tức thời.
- [ ] **Email Digest:** Gửi bản tin tổng hợp vào mỗi sáng (7:00 AM).
- [ ] **Web Dashboard:** Xây dựng một giao diện đơn giản (Streamlit hoặc Next.js) để xem biểu đồ và tin tức tổng hợp.

## 6. Tự động hóa & Vận hành (Deployment)
- [ ] **Lập lịch (Scheduling):** Sử dụng Cron Jobs (Linux), GitHub Actions, hoặc các công cụ No-code như n8n/Make.com.
- [ ] **Lưu trữ dữ liệu:** Lưu trữ lịch sử tin tức vào database (PostgreSQL, Supabase) để phân tích xu hướng dài hạn.
- [ ] **Kiểm thử & Tinh chỉnh:** Theo dõi độ chính xác của tóm tắt AI và điều chỉnh Prompt nếu cần.

---
*Chúc bạn sớm hoàn thiện Agent của mình!*
