import os
import requests
import time
import re
from bs4 import BeautifulSoup

API_URL = "https://lotr.fandom.com/api.php"
START_PAGE = "Middle-earth"
PRIORITY_PAGES = [
    "Aragorn II",
    "Elrond",
    "Isildur",
    "Frodo Baggins",
    "Gimli",
    "Bilbo Baggins",
    "Thranduil",
    "Galadriel",
    "Gandalf",
    "Boromir",
    "Legolas",
    "Arwen",
    "Sauron",
    "Saruman",
    "Faramir",
    "Samwise Gamgee",
    "Peregrin Took",
    "Meriadoc Brandybuck",
    "Gollum",
    "Middle-earth",
    "Gondor",
    "Eriador",
    "Lindon",
    "Minas Tirith",
    "Mordor",
    "Rivendell",
    "Rohan",
    "Minas Morgul",
    "Hobbits",
    "Elves",
    "Dwarves",
    "Orcs",
    "Goblins",
    "Ents",
    "Maiar",
]
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "knowledge_base")
MAX_PAGES = 35
 
HEADERS = {
    'User-Agent': 'Bot-Architecture-AI/1.0 (contact@example.com)'
}

def clean_filename(title):
    clean = re.sub(r'[^\w\s-]', '', title).strip().lower()
    return re.sub(r'[-\s]+', '_', clean) + ".md"

def clean_text(text):
    return re.sub(r'\s+', ' ', text).strip()

def get_page_content(title):
    params = {
        'action': 'parse',
        'page': title,
        'format': 'json',
        'prop': 'text|links',
        'redirects': 1
    }
    
    try:
        print(f"API request for: {title}")
        response = requests.get(API_URL, params=params, headers=HEADERS, timeout=10)
        data = response.json()
        
        if 'error' in data:
            print(f"API error: {data['error'].get('info')}")
            return None, None, []
            
        parse = data.get('parse', {})
        html_content = parse.get('text', {}).get('*', '')
        links = [link['*'] for link in parse.get('links', []) if link.get('ns') == 0]
        
        return parse.get('title'), html_content, links
        
    except Exception as e:
        print(f"Error requesting {title}: {e}")
        return None, None, []

def parse_html_to_markdown(html, title):
    soup = BeautifulSoup(html, 'html.parser')
    
    for tag in soup(['script', 'style', 'aside', 'figure', 'div.toc', 'table.infobox']):
        tag.decompose()
        
    for tag in soup.find_all():
        if len(tag.get_text(strip=True)) == 0 and tag.name not in ['br', 'img']:
            tag.extract()

    text_content = []
    text_content.append(f"# {title}")
    
    for element in soup.find_all(['p', 'h2', 'h3', 'ul', 'ol']):
        if element.name in ['h2', 'h3']:
            text = element.get_text().replace('[edit]', '').strip()
            text_content.append(f"\n## {text}")
        elif element.name == 'p':
            text = clean_text(element.get_text())
            if text:
                text_content.append(text)
        elif element.name in ['ul', 'ol']:
            items = []
            for li in element.find_all('li'):
                items.append(f"- {clean_text(li.get_text())}")
            if items:
                text_content.append("\n".join(items))
                
    return "\n\n".join(text_content)

def main():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    
    visited = set()
    queue = PRIORITY_PAGES + [START_PAGE]
    count = 0
    
    while queue and count < MAX_PAGES:
        page_title = queue.pop(0)
        
        if page_title in visited:
            continue
            
        visited.add(page_title)
        
        real_title, html, links = get_page_content(page_title)
        
        if real_title and html:
            markdown = parse_html_to_markdown(html, real_title)
            
            if len(markdown) < 200:
                print(f"Skipping short article: {real_title}")
                continue

            filename = clean_filename(real_title)
            filepath = os.path.join(OUTPUT_DIR, filename)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(markdown)
            
            print(f"Saved: {filename} (Links: {len(links)})")
            count += 1
            
            for link in links:
                if link not in visited:
                    queue.append(link)
                    
        time.sleep(1)

    print(f"\nScraped {count} pages.")

if __name__ == "__main__":
    main()