import json
import os
import re

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DIR = os.path.join(BASE_DIR, "knowledge_base_raw")
TARGET_DIR = os.path.join(BASE_DIR, "knowledge_base")
MAP_FILE = os.path.join(BASE_DIR, "terms_map.json")

def load_map(map_path):
    with open(map_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def process_file(file_path, target_path, terms_map, pattern):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    def replace_func(match):
        return terms_map[match.group(0)]

    new_content = pattern.sub(replace_func, content)

    with open(target_path, 'w', encoding='utf-8') as f:
        f.write(new_content)

def main():
    if not os.path.exists(TARGET_DIR):
        os.makedirs(TARGET_DIR)

    print(f"Loading map from {MAP_FILE}...")
    try:
        terms_map = load_map(MAP_FILE)
    except FileNotFoundError:
        print(f"Error: {MAP_FILE} not found.")
        return

    sorted_keys = sorted(terms_map.keys(), key=len, reverse=True)
    
    escaped_keys = [re.escape(k) for k in sorted_keys]
    pattern_str = r'\b(' + '|'.join(escaped_keys) + r')\b'
    pattern = re.compile(pattern_str)

    if not os.path.exists(RAW_DIR):
         print(f"Error: {RAW_DIR} not found.")
         return

    files = os.listdir(RAW_DIR)
    count = 0
    for filename in files:
        if filename.startswith('.'): 
            continue
        
        src_path = os.path.join(RAW_DIR, filename)
        dst_path = os.path.join(TARGET_DIR, filename)
        
        if os.path.isfile(src_path):
            process_file(src_path, dst_path, terms_map, pattern)
            count += 1
            
    print(f"Processed {count} files. Output in {TARGET_DIR}")

if __name__ == "__main__":
    main()
