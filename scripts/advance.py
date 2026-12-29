"""Advance only a fully explained public snapshot. Unknown changes stay pending."""
import base64
import json
import re
from decimal import Decimal
from pathlib import Path
from check_algorithm_updates import ROOT, get, read_json, sha

PARAMS = 'vm-ranker/params.rs'
FIELDS = [
    ('FavoriteWeight', 'favorite_weight'),
    ('ReplyWeight', 'reply_weight'),
    ('QuoteWeight', 'quote_weight'),
    ('ShareViaCopyLinkWeight', 'share_via_copy_link_weight'),
    ('BidirectionalFollowReplyWeightBoost', 'bidirectional_follow_reply_weight_boost'),
    ('OonWeightFactor', 'oon_weight_factor'),
]

def blob(key):
    row = get('/git/blobs/' + sha(key))
    if row['encoding'] != 'base64' or row['sha'] != key or row['size'] > 500000:
        raise ValueError('Bad blob')
    data = base64.b64decode(row['content'])
    if len(data) != row['size']:
        raise ValueError('Incomplete blob')
    return data.decode('utf-8')

def parse(text):
    values = []
    masked = re.sub(r'\A// mirrored from config feature-switch defaults; last sync [0-9:T-]+Z\n', '', text)
    for symbol, key in FIELDS:
        pattern = (r'param!\(\s*' + symbol + r',\s*f64,\s*"rust_home_mixer_' + key +
                   r'",\s*([0-9]{1,4}(?:\.[0-9]{1,9})?)\s*\);')
        found = list(re.finditer(pattern, masked))
        if len(found) != 1:
            raise ValueError('Unexpected parameter structure')
        match = found[0]
        value = Decimal(match[1])
        if value <= 0 or value > (1 if symbol == 'OonWeightFactor' else 100):
            raise ValueError('Out of automatic range')
        values.append(value)
        masked = masked[:match.start(1)] + '#' + masked[match.end(1):]
    return masked, values

def phrases(values):
    f, r, q, c, b, o, total = [format(v.normalize(), 'f') for v in [*values, values[1]+values[4]]]
    return [
        f'favorite {f}, reply {r}, quote {q} and copy-link {c}',
        f'additive default of {b} can change the predicted reply term from {r} to {total}',
        f'ordinary OON scalar default is {o}',
        f'Base {r} plus default boost {b} gives {total}',
        f'The {o} setting', f'scalar defaults to {o}',
        f'系数分别为 {f}、{r}、{q}、{c}', f'由 {r} 加 {b} 得 {total}',
        f'{o} 出现在', f'默认 {o}，话题'
    ]

def plan(report, root=ROOT, fetch=blob):
    old, new = report['old'], report['observed']
    if old != read_json(root/'data/source-snapshot.json'):
        raise RuntimeError('Baseline changed')
    if old['branch'] != new['branch'] or old['releases'] != new['releases']:
        return None
    files = report['files']
    if len(files) != 1 or files[0]['path'] != PARAMS:
        return None
    entry = files[0]
    if not entry['before'] or not entry['after']:
        return None
    before, after = (fetch(entry[key]) for key in ('before','after'))
    try:
        mask, a = parse(before)
        other, b = parse(after)
    except ValueError:
        return None
    if mask != other or before.count('\n') != after.count('\n') or a == b:
        return None
    for src in read_json(root/'data/sources.json'):
        if src['path'] == PARAMS:
            lines = after.splitlines()
            if len(lines) < src['line'] or src['symbol'] not in lines[src['line']-1]:
                return None
    files = [root/'data/algorithm-rules.json',root/'data/sources.json',*sorted((root/'references').glob('*.md'))]
    texts = {p:p.read_text(encoding='utf8') for p in files}
    # Verify old claims before rendering. Replace all values in one pass.
    previous = phrases(a)
    for phrase, expected in zip(previous, (3,2,2,1,1,1,1,1,1,1)):
        if sum(s.count(phrase) for s in texts.values()) != expected:
            return None
    replacements = dict(zip(previous, phrases(b)))
    replacements[sha(old['commit'])] = sha(new['commit'])
    pattern = re.compile('|'.join(map(re.escape,replacements)))
    return {p:pattern.sub(lambda m: replacements[m[0]],s) for p,s in texts.items()}

def encode(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)+'\n'

def advance(report, root=ROOT, fetch=blob):
    path = root/'data/algorithm-version.json'
    version = read_json(path)
    edits = plan(report, root, fetch) if report['changed'] else None
    pending = [report['key']] if report['changed'] and not edits else []
    state = 'updated' if edits else ('review' if pending else 'unchanged')
    if edits:
        stamp = report['checked_at']
        version.update(upstream_commit=report['observed']['commit'], last_verified_at=stamp,
                       verification_status='verified_numeric_delta',
                       knowledge_version=stamp[:10]+'.'+stamp[11:19].replace(':',''))
        edits[root/'data/source-snapshot.json'] = encode(report['observed'])
        for name, field in [('sources','checked_on'), ('algorithm-rules','verified_on')]:
            target = root/f'data/{name}.json'
            rows = json.loads(edits[target])
            for row in rows:
                if row.get('commit') == version['upstream_commit'] and row.get(field):
                    row[field] = stamp[:10]
            edits[target] = encode(rows)
        log = root/'CHANGELOG.md'
        edits[log] = log.read_text(encoding='utf8').replace('# Changelog\n',
            f"# Changelog\n\n## {version['knowledge_version']}\n\nVerified public defaults in [upstream diff]({report['compare']}). Production rollout unknown.\n",1)
        for target, text in edits.items():
            target.write_text(text,encoding='utf8')
    if edits or pending != version['pending_updates']:
        version.update(last_checked_at=report['checked_at'],pending_updates=pending)
        path.write_text(encode(version),encoding='utf8')
    return state

if __name__ == '__main__':
    print(advance(read_json(ROOT/'.monitor/report.json')))
