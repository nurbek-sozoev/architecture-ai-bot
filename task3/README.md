# Задание 3

## Зависимости

- Embeddings Model `sentence-transformers/all-MiniLM-L6-v2`
  - Размерность: 384
- Vector Database `ChromaDB` в папке `chroma_db`
- Text Splitter `RecursiveCharacterTextSplitter`
  - Chunk size: 1000
  - Chunk overlap: 200

## Описние файлов

- `build_index.py` - Скрипт для создания индекса
- `chroma_db/` - Директория с файлами индекса (sqlite3 + bin)
- `requirements.txt` - Необходимые библиотеки

## Как запустить

```bash
python build_index.py
```
