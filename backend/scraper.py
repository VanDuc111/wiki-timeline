import re
import requests
import json
from urllib.parse import unquote

def parse_date_to_sortable(date_str):
    try:
        year, month, day = 0, 1, 1
        year_match = re.search(r'năm\s+(\d{3,4})', date_str, re.I)
        if year_match: year = int(year_match.group(1))
        month_match = re.search(r'tháng\s+(\d{1,2})', date_str, re.I)
        if month_match: month = int(month_match.group(1))
        day_match = re.search(r'ngày\s+(\d{1,2})', date_str, re.I)
        if day_match: day = int(day_match.group(1))
        return (year, month, day)
    except:
        return (0, 0, 0)

def extract_timeline_events(url):
    """
    Scraper v5.0: Lọc sạch rác thư mục, nhà xuất bản và sự kiện lạc quẻ.
    """
    try:
        decoded_url = unquote(url)
        page_name = decoded_url.split('/wiki/')[-1].split('?')[0].split('#')[0]
        
        api_url = f"https://vi.wikipedia.org/w/api.php"
        params = {
            "action": "parse", "page": page_name, "format": "json", "prop": "text", "utf8": 1, "redirects": 1
        }
        
        headers = {'User-Agent': 'WikiTimelineVisualizer/5.0'}
        response = requests.get(api_url, params=params, headers=headers, timeout=20)
        data = response.json()
        if "error" in data: return {"error": data["error"].get("info")}
            
        html_content = data["parse"]["text"]["*"]
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # 1. LOẠI BỎ CÁC VÙNG CÓ KHẢ NĂNG CHỨA RÁC THAM KHẢO CAO
        for noise in soup.find_all(['style', 'script', 'sup', 'table', 'div'], 
                                   class_=['navbox', 'sidebar', 'metadata', 'reflist', 'references', 'ambox', 'printfooter']):
            noise.decompose()
            
        # Xóa triệt để các danh sách trích dẫn cite_note
        for cite in soup.find_all(['li', 'span'], id=re.compile(r'cite_note|ref_', re.I)):
            cite.decompose()

        content = soup.find(class_='mw-parser-output')
        if not content: return {"error": "Nội dung trống."}

        # 2. TRÍCH XUẤT VÀ LỌC NỘI DUNG TỪNG CÂU
        raw_events = []
        date_pattern = re.compile(
            r'((?:(?:Ngày\s+)?\d{1,2}\s+tháng\s+\d{1,2}\s+năm\s+\d{3,4})|(?:Tháng\s+\d{1,2}\s+năm\s+\d{3,4})|(?:[Nn]ăm\s+\d{3,4}))',
            re.IGNORECASE
        )
        
        # Blacklist từ khóa thư mục
        bibliography_blacklist = [
            'nhà xuất bản', 'tác giả', 'bản in', 'tái bản', 'biên tập', 'trang ', 
            ' phát hành', 'isbn', 'issn', 'doi:', 'imdb', 'history news', 'lưu trữ',
            'truy cập ngày', 'trích xuất từ'
        ]
        
        for tag in content.find_all(['p', 'li']):
            # Bỏ qua nếu tag nằm trong vùng tham khảo
            if any(p.get('class') and 'reflist' in p.get('class') for p in tag.parents):
                continue

            text = tag.get_text(" ", strip=True)
            text = re.sub(r'\[.*?\]', '', text) # Xóa mọi thứ trong ngoặc vuông [63]
            text = re.sub(r'[\s\u00a0\u200b\u2009]+', ' ', text)
            
            if len(text) < 35 or any(word in text.lower() for word in bibliography_blacklist):
                continue

            sentences = re.split(r'(?<=[.!?])\s+', text)
            for i, s in enumerate(sentences):
                match = date_pattern.search(s)
                if match:
                    date_str = match.group(1).strip()
                    # Thu hoạch ngữ cảnh
                    desc = sentences[i-1] + " " + s if i > 0 else s
                    raw_events.append({
                        "date": date_str, "description": desc.strip(),
                        "sort_key": parse_date_to_sortable(date_str)
                    })

        # 3. GỘP VÀ LỌC TRÙNG
        grouped = {}
        for ev in raw_events:
            d = ev["date"]
            if d not in grouped: grouped[d] = {"date": d, "descriptions": [], "sort_key": ev["sort_key"]}
            if ev["description"] not in grouped[d]["descriptions"]:
                grouped[d]["descriptions"].append(ev["description"])

        # 4. SẮP XẾP VÀ XUẤT BẢN
        final = []
        for d in grouped.values():
            final.append({
                "date": d["date"], "title": d["date"],
                "description": "\n\n".join(d["descriptions"]),
                "sort_key": d["sort_key"]
            })

        final.sort(key=lambda x: x["sort_key"])
        
        # BỎ BỚT SỰ KIỆN NĂM CỰC HIỆN ĐẠI NẾU BÀI VIẾT LÀ CỔ ĐẠI (Historical Filter)
        if len(final) > 10:
            avg_year = sum(e["sort_key"][0] for e in final) / len(final)
            # Nếu năm > avg_year + 100 năm VÀ chứa từ khóa nghi vấn, thì bỏ
            final = [e for e in final if not (e["sort_key"][0] > avg_year + 100 and any(w in e["description"].lower() for w in ['in lại', 'tái bản', 'nhà xuất bản']))]

        for item in final: del item["sort_key"]
        return final[:60]
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    test_url = "https://vi.wikipedia.org/wiki/Kh%C3%A1ng_chi%E1%BA%BFn_ch%E1%BB%91ng_Nguy%C3%AAn_M%C3%B4ng_l%E1%BA%A7n_th%E1%BB%A9_ba"
    res = extract_timeline_events(test_url)
    print(f"--- KẾT QUẢ V5.0: {len(res)} sự kiện.")
    for e in res[-2:]: # Xem các sự kiện cuối (thường là rác)
        print(f"[{e['date']}] -> {e['description'][:100]}...")
