# -*- coding: utf-8 -*-
"""Liet ke nhung anh/video van con la placeholder (chua duoc thay bang anh that).

Chay:  python tools/kiem-tra-anh.py
"""
import os, sys, io, re

MARK = b'TROGIANG_PLACEHOLDER'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = ['docs/trogiang/overrall.md', 'docs/trogiang/teacher.md', 'docs/trogiang/sinhvien.md']

def is_placeholder(path):
    try:
        with open(path, 'rb') as f:
            return MARK in f.read()
    except IOError:
        return False

missing, todo, done = [], [], 0
for doc in DOCS:
    p = os.path.join(ROOT, doc)
    if not os.path.exists(p):
        continue
    text = io.open(p, encoding='utf-8').read()
    for rel in re.findall(r'!\[[^\]]*\]\((/img/[^)]+)\)', text):
        full = os.path.join(ROOT, 'static', rel.lstrip('/').replace('/', os.sep))
        if not os.path.exists(full):
            missing.append((doc, rel))
        elif is_placeholder(full):
            todo.append((doc, rel))
        else:
            done += 1

if todo:
    print('\nCON %d ANH/VIDEO CHUA THAY (van la placeholder):\n' % len(todo))
    cur = None
    for doc, rel in todo:
        if doc != cur:
            print('  [%s]' % doc); cur = doc
        print('    - static%s' % rel.replace('/', os.sep))

if missing:
    print('\nTHIEU HAN FILE (%d) - link tro toi file khong ton tai:\n' % len(missing))
    for doc, rel in missing:
        print('    - static%s   (%s)' % (rel.replace('/', os.sep), doc))

total = done + len(todo) + len(missing)
print('\nTONG KET: %d/%d da co anh that.' % (done, total))
if not todo and not missing:
    print('Hoan tat - khong con placeholder nao.')
sys.exit(1 if (todo or missing) else 0)
