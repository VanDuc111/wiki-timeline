# ⏳ Wiki Timeline Visualizer

Trình trực quan hóa dòng thời gian thông minh từ Wikipedia. Tự động bóc tách các mốc lịch sử, gộp sự kiện trùng lặp và sắp xếp trình tự thời gian chuyên nghiệp.

![Preview](https://img.shields.io/badge/Version-5.0_Stable-blue?style=for-the-badge)
![Tech](https://img.shields.io/badge/FastAPI-React-teal?style=for-the-badge)

## 🚀 Tính năng nổi bật (v1.0)

- **Scraper Thông minh:** Tự động nhận diện mốc thời gian (Ngày/Tháng/Năm) từ Wikipedia Tiếng Việt.
- **Lọc nhiễu cao cấp:** Loại bỏ rác thư mục, nhà xuất bản, và các trích dẫn gây loãng dữ liệu.
- **Gộp sự kiện (Intelligent Grouping):** Nhiều diễn biến trong cùng một ngày sẽ được gộp vào một thẻ Timeline duy nhất.
- **Sắp xếp Chronological:** Tự động sắp xếp các sự kiện từ cổ đại đến hiện đại.
- **Giao diện Premium:** Thiết kế Dark Mode, Glassmorphism và hiệu ứng ánh sáng hiện đại.
- **Lịch sử tìm kiếm:** Lưu lại các bài viết bạn đã từng xem để truy cập nhanh.

## 🛠️ Công nghệ sử dụng

- **Frontend:** React + TypeScript, Tailwind CSS, Framer Motion, Lucide Icons, React-Chrono.
- **Backend:** Python (FastAPI), BeautifulSoup4, Wikipedia API.

## 📦 Hướng dẫn cài đặt

### 1. Chạy Backend

```bash
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### 2. Chạy Frontend

```bash
cd frontend
npm install
npm run dev
```

## 📝 Giấy phép

Dự án được phát triển cho mục đích giáo dục và nghiên cứu lịch sử.
