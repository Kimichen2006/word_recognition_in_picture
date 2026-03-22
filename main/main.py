!pip install easyocr -q

import urllib.request
import os
import easyocr

# 圖片檔案地址
file_name = "Frieren.jpg"

if not os.path.exists(file_name):
    print(f"正在從 GitHub 下載 {file_name}...")
    urllib.request.urlretrieve(url, file_name)
    print("下載完成。")
else:
    print(f"{file_name} 已存在，跳過下載。")

# 初始化 EasyOCR Reader 包含繁體中文 'ch_tra' 與英文 'en'
# 注意：第一次執行會下載模型檔，需要一點時間
reader = easyocr.Reader(['ch_tra', 'en'])

# 辨識圖片文字
print("正在辨識文字...")
results = reader.readtext(file_name)

# 印出辨識結果：文字座標、文字本身、信心度
print(f"\n{'文字座標':<40} | {'文字本身':<20} | {'信心度'}")
print("-" * 80)

for (bbox, text, prob) in results:
    print(f"{str(bbox):<40} | {text:<20} | {prob:.4f}")
