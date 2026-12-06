import os

# One line: list every group of byte-identical files under the current directory.
LINE = "import hashlib as h,pathlib as p,collections as c;d=c.defaultdict(list);[d[h.sha1(f.read_bytes()).digest()].append(f) for f in p.Path().rglob('*') if f.is_file()];[print(*v) for v in d.values() if len(v)>1]"

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as out:
    out.write(LINE)
