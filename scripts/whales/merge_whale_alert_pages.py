#!/usr/bin/env python3
"""Merge saved x-MCP get_users_posts result files (@whale_alert, user id 1039833297751302144) into one JSON.
usage: merge_whale_alert_pages.py OUT.json REQUESTED_START_TIME_ISO PAGE1.txt PAGE2.txt ...
Output: {requested_start_time, complete, n_pages, posts:[{id,created_at,text}]}
complete=True only when the last (oldest) page had no next_token, i.e. paging reached REQUESTED_START_TIME.
(post text is only used for parsing by whale_snapshot.py; the logged files keep parsed fields + post ids, not text)"""
import json, sys
def load(p):
    t = open(p, errors='ignore').read(); i = t.find('{"data"')
    if i < 0: return [], None
    o, _ = json.JSONDecoder().raw_decode(t[i:])
    return [{'id': x['id'], 'created_at': x['created_at'], 'text': x.get('text', '')} for x in o.get('data', [])], o.get('meta', {})
seen = {}; complete = False
for p in sys.argv[3:]:
    posts, meta = load(p)
    for x in posts: seen[x['id']] = x
    if meta is not None and not meta.get('next_token'): complete = True
posts = sorted(seen.values(), key=lambda x: x['created_at'], reverse=True)
json.dump({'requested_start_time': sys.argv[2], 'complete': complete, 'n_pages': len(sys.argv) - 3, 'posts': posts}, open(sys.argv[1], 'w'))
print('posts', len(posts), 'complete', complete, 'newest', posts[0]['created_at'] if posts else None, 'oldest', posts[-1]['created_at'] if posts else None)
