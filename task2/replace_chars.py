import os

target_dir = 'task2/knowledge_base_raw'
replacements = {
    'ó': 'o',
    'í': 'i',
    'ú': 'u',
    'ë': 'e',
    'Ñ': 'N',
    'é': 'e',
    'É': 'E',
    'ô': 'o',
    'ö': 'o',
    'ä': 'a',
    'á': 'a',
    'û': 'u',
    'Ú': 'U'
}

for filename in os.listdir(target_dir):
    if filename.endswith('.md'):
        filepath = os.path.join(target_dir, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        new_content = content
        for old_char, new_char in replacements.items():
            new_content = new_content.replace(old_char, new_char)
            
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated {filename}")
