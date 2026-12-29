"""Fetch only public evidence. No draft arguments, credentials, or remote code."""
import json
import os
import re
import tempfile
import time
from datetime import datetime
from pathlib import Path
from urllib.request import urlopen

URL = 'https://github.com/jadysfoo/x-algorithm-skill/releases/latest/download/knowledge.json'
ROOT = Path(__file__).resolve().parents[1]
CACHE = Path.home()/'.cache/x-algorithm/evidence-v1.json'

def fetch():
    with urlopen(URL, timeout=8) as response:
        raw = response.read(500001)
        if len(raw)>500000 or not response.url.startswith('https://'):
            raise ValueError('Invalid response')
        return json.loads(raw)

def checked(data):
    v = data['version']
    commit = v['upstream_commit']
    if (data['schema'] != 1 or v['upstream_repository'] != 'https://github.com/xai-org/x-algorithm'
            or not re.fullmatch('[a-f0-9]{40}',commit)):
        raise ValueError('Invalid feed')
    for key in ['last_checked_at','last_verified_at']:
        if not datetime.fromisoformat(v[key].replace('Z','+00:00')).tzinfo:
            raise ValueError('Missing timezone')
    rules = data['rules']
    ids = {r['id'] for r in rules}
    if len(ids)!=len(rules) or not {f'XA-{i:03}' for i in range(1,30)} <= ids:
        raise ValueError('Incomplete rules')
    for rule in rules:
        url = rule['source']
        if not url.startswith(('https://github.com/xai-org/x-algorithm/blob/'+commit+'/', 'https://help.x.com/')):
            raise ValueError('Invalid source')
        if not all(isinstance(rule[k],str) and rule[k] for k in
                   ['explanation','scope','status','creator_implication','cannot_determine']):
            raise ValueError('Invalid rule')
    return data

def rank(data):
    v = data['version']
    return tuple(datetime.fromisoformat(v[k].replace('Z','+00:00')) for k in
                 ('last_verified_at','last_checked_at'))

def sync(local, cache=CACHE, download=fetch, now=None):
    now = time.time() if now is None else now
    best = checked(local)
    errors = (OSError, ValueError, KeyError, TypeError, AttributeError, OverflowError)
    try:
        saved = json.loads(cache.read_text(encoding='utf8'))
        previous = checked(saved['data'])
        if rank(previous) >= rank(best):
            best = previous
            if 0 <= now - saved['at'] < 86400:
                return best, 'cached'
    except errors:
        pass
    try:
        new = checked(download())
        if rank(new) < rank(best):
            return best, 'older-feed-ignored'
    except errors:
        return best, 'offline-or-invalid'
    try:
        cache.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=cache.parent,mode='w',encoding='utf8',delete=False) as f:
            json.dump(dict(data=new, at=now), f)
        os.replace(f.name,cache)
    except OSError:
        return new, 'session-only'
    return new, 'synced'

if __name__ == '__main__':
    def load(name):
        return json.loads((ROOT/'data'/name).read_text(encoding='utf8'))
    data, state = sync(dict(schema=1,version=load('algorithm-version.json'),rules=load('algorithm-rules.json')))
    import sys
    selected = set(sys.argv[1:])
    print(json.dumps(dict(state=state,version=data['version'],rules=[
        r for r in data['rules'] if not selected or r['id'] in selected]),ensure_ascii=False))
