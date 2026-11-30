"""Quick test of knowledge base loading"""

from pathlib import Path

kb_path = Path('knowledge_base')
print(f"Knowledge base path: {kb_path}")
print(f"Path exists: {kb_path.exists()}")
print(f"Path is directory: {kb_path.is_dir()}")

if kb_path.exists():
    files = list(kb_path.rglob('*.txt'))
    print(f"Found {len(files)} text files")
    
    for f in files[:5]:
        print(f"  - {f.relative_to(kb_path)}")
        with open(f, 'r', encoding='utf-8') as file:
            content = file.read()
            print(f"    Length: {len(content)} chars")
            print(f"    Preview: {content[:100]}")
