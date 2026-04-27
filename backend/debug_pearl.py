import requests
from bs4 import BeautifulSoup
import re

url = "https://vi.wikipedia.org/wiki/Tr%E1%BA%ADn_Tr%C3%A2n_Ch%C3%A2u_C%E1%BA%A3ng"
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

print(f"--- Đang tải: {url}")
r = requests.get(url, headers=headers)
soup = BeautifulSoup(r.text, 'html.parser')
content = soup.find(class_='mw-parser-output')

if not content:
    print("LỖI: Không tìm thấy mw-parser-output!")
else:
    ps = content.find_all('p')
    print(f"--- Số lượng đoạn văn <p> tìm thấy: {len(ps)}")
    if len(ps) > 0:
        for i, p in enumerate(ps[:3]):
            text = p.get_text().strip()
            print(f"Đoạn {i+1}: {text[:150]}...")
            # Kiểm tra xem có chữ 'tháng' hay 'năm' không
            if 'tháng' in text.lower():
                print("   => CÓ chữ 'tháng' trong đoạn này!")
            if 'năm' in text.lower():
                print("   => CÓ chữ 'năm' trong đoạn này!")
