from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from scraper import extract_timeline_events
import uvicorn
from urllib.parse import unquote

app = FastAPI(
    title="Wiki Timeline API",
    description="API trích xuất mốc thời gian từ bài viết Wikipedia.",
    version="1.0.0"
)

# Cấu hình CORS để Frontend (React/Vite) có thể gọi API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Wiki Timeline API is running. Use /api/extract-timeline?url=..."}

@app.get("/api/extract-timeline")
async def get_timeline(url: str = Query(..., description="Link Wikipedia cần trích xuất")):
    # Xử lý giải mã URL để tránh lỗi mã hóa kép (Double Encoding)
    decoded_url = unquote(url)
    
    if not decoded_url.startswith("https://"):
        raise HTTPException(status_code=400, detail="URL không hợp lệ. Phải bắt đầu bằng https://")
    
    if "wikipedia.org" not in decoded_url:
        raise HTTPException(status_code=400, detail="Chỉ hỗ trợ liên kết từ Wikipedia.")

    results = extract_timeline_events(decoded_url)
    
    if isinstance(results, dict) and "error" in results:
        raise HTTPException(status_code=500, detail=results["error"])
        
    if not results:
        return {
            "url": decoded_url,
            "count": 0,
            "events": [],
            "status": "No events found"
        }

    return {
        "url": decoded_url,
        "count": len(results),
        "events": results,
        "status": "success"
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
