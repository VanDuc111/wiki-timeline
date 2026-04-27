# Kế hoạch Dự án: Wiki Timeline Visualizer

Dự án này nhằm xây dựng một trang web cho phép người dùng nhập vào một đường link Wikipedia và tự động trích xuất các mốc thời gian, sự kiện để tạo thành một dòng thời gian (timeline) trực quan, sinh động.

## 1. Đề xuất Công nghệ & Ngôn ngữ (Tech Stack)

### Backend (Xử lý dữ liệu & Crawl)
**Khuyến nghị: Python (FastAPI)**
*   **Web Scraping:** `BeautifulSoup4` và `requests` để tải và phân tích cú pháp HTML từ Wikipedia.
*   **API Framework:** `FastAPI` (cho hiệu năng cao và dễ dàng build OpenAPI/Swagger Docs).

### Frontend (Giao diện & Trực quan hóa)
**Khuyến nghị: TypeScript + React**
*   **Framework:** `React + Vite`.
*   **Styling:** `Tailwind CSS`.
*   **Thư viện trực quan hóa:** `react-chrono` (Rất đẹp để vẽ timeline ngang/dọc, hỗ trợ autoplay).

---

## 2. Luồng hoạt động (Workflow)

1.  **Input:** Người dùng dán link Wikipedia vào thanh tìm kiếm trên Web.
2.  **Request:** Frontend gửi link này xuống Backend qua REST API (`/api/extract-timeline`).
3.  **Scraping & Parsing (Backend):** Cào nội dung bài viết, phân tích các thẻ `<ul>`, `<li>`, `<table>` để lấy các sự kiện chứa cấu trúc `[Năm/Ngày] – [Sự kiện]`.
4.  **Data Structuring:** Backend chuẩn hóa thành mảng JSON `[{ "date": "...", "title": "...", "description": "..." }]`.
5.  **Render:** Frontend hiển thị dưới dạng Timeline động.

---

## 3. Lộ trình thực hiện (Implementation Plan)

### Giai đoạn 1: Prototype Xử lý dữ liệu (Cốt lõi)
*   Khởi tạo môi trường Python.
*   Viết script lấy URL Wikipedia và dùng `BeautifulSoup` để cào nội dung.
*   Tạo thuật toán bóc tách dữ liệu mốc thời gian và mô tả sự kiện.

### Giai đoạn 2: Xây dựng Backend API
*   Lắp script xử lý vào `FastAPI`.
*   Thiết kế API endpoints.

### Giai đoạn 3: Xây dựng Giao diện Frontend
*   Khởi tạo React + Vite + Tailwind.
*   Gắn thanh tìm kiếm và hiển thị dạng thẻ.
*   Tích hợp thư viện Timeline (`react-chrono`).

---

## 🚀 Tầm nhìn & Lộ trình tương lai (Future Roadmap)

### 1. Trực quan hóa Đa chiều (Advanced Visualization)
- **Non-linear Timeline:** Hiển thị nhiều nhánh lịch sử song song (ví dụ: các chiến trường khác nhau).
- **Interactive Map:** Tích hợp bản đồ. Nhấn vào mốc thời gian -> Bản đồ tự di chuyển tới vị trí sự kiện.
- **Deep Zoom:** Phóng to từ thế kỷ xuống chi tiết từng ngày.

### 2. Trí tuệ Nhân tạo trong Trích xuất
- **Semantic Extraction:** Sử dụng LLM hoặc NLP để hiểu các mốc thời gian khó (ví dụ: "Ba năm sau khi lên ngôi").
- **Tóm tắt tự động:** Chuyển các đoạn văn dài thành mô tả súc tích 20 chữ.

### 3. Trải nghiệm Cá nhân hóa
- **Personal Notes:** Cho phép người dùng ghi chú trực tiếp (@[docs.md]) vào các mốc quan trọng.
- **Export Data:** Xuất dữ liệu ra Excel/JSON cho nghiên cứu.
