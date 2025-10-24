import json
import os
import re
import time
from datetime import datetime


def load_json(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ File không tồn tại: {path}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(data, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"✅ Đã lưu file JSON: {path}")


def save_txt(lines, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line.strip() + "\n")
    print(f"✅ Đã lưu file TXT: {path}")


def normalize_text(text):
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def remove_html_tags(text):
    return re.sub(r'<.*?>', '', text)


def truncate_text(text, max_length=200):
    return text[:max_length] + "..." if len(text) > max_length else text


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"⏱️ {func.__name__} chạy trong {end - start:.2f} giây.")
        return result
    return wrapper


def log(message, mode="info"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    icons = {"info": "ℹ️", "warn": "⚠️", "error": "❌"}
    icon = icons.get(mode, "ℹ️")
    print(f"[{timestamp}] {icon} {message}")


def validate_qa_pairs(data):
    valid_count = 0
    for item in data:
        if "text" in item and "qtype" in item:
            valid_count += 1
        else:
            log(f"Thiếu trường trong item: {truncate_text(str(item))}", mode="warn")
    log(f"Tổng {valid_count}/{len(data)} bản ghi hợp lệ.")
    return valid_count
import json
import os
import re
import time
from datetime import datetime


def load_json(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ File không tồn tại: {path}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(data, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"✅ Đã lưu file JSON: {path}")


def save_txt(lines, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line.strip() + "\n")
    print(f"✅ Đã lưu file TXT: {path}")


def normalize_text(text):
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def remove_html_tags(text):
    return re.sub(r'<.*?>', '', text)


def truncate_text(text, max_length=200):
    return text[:max_length] + "..." if len(text) > max_length else text


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"⏱️ {func.__name__} chạy trong {end - start:.2f} giây.")
        return result
    return wrapper


def log(message, mode="info"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    icons = {"info": "ℹ️", "warn": "⚠️", "error": "❌"}
    icon = icons.get(mode, "ℹ️")
    print(f"[{timestamp}] {icon} {message}")


def validate_qa_pairs(data):
    valid_count = 0
    for item in data:
        if "text" in item and "qtype" in item:
            valid_count += 1
        else:
            log(f"Thiếu trường trong item: {truncate_text(str(item))}", mode="warn")
    log(f"Tổng {valid_count}/{len(data)} bản ghi hợp lệ.")
    return valid_count
