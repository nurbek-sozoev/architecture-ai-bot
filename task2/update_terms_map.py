import json
import os

def apply_rules(text):
    result = []
    for char in text:
        is_upper = char.isupper()
        c = char.lower()
        
        if c == 'm':
            c = 'n'
        elif c == 'n':
            c = 'm'
        
        if c == 'l':
            c = 'f'
        elif c == 'f':
            c = 'l'
        
        if c == 'r':
            c = 'z'
        elif c == 'z':
            c = 'r'
        
        if c == 'd':
            c = 't'
        elif c == 't':
            c = 'd'
        
        if c == 'c':
            c = 's'
        elif c == 's':
            c = 'c'
        
        if c == 'f':
            c = 'g'
        elif c == 'g':
            c = 'f'
        
        if c == 'k':
            c = 'c'
        elif c == 'c':
            c = 'k'
        
        if is_upper:
            c = c.upper()
        result.append(c)
    return "".join(result)

file_path = 'task2/terms_map.json'

if not os.path.exists(file_path):
    print(f"File not found: {file_path}")
    exit(1)

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

new_data = {}
for key in data:
    new_data[key] = apply_rules(key)

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(new_data, f, indent=4, ensure_ascii=False)

print("Successfully updated terms_map.json")
