"""Read-only checks. Usage: python scan.py NEW_LABEL [--retry PREVIOUS_LABEL]"""
import base64
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys
import time
from urllib.parse import urlencode

import requests
from bs4 import BeautifulSoup

GH = "https://api.github.com/"
RAW = "https://raw.githubusercontent.com/"
HX = "https://hexagonmath.org/"
AR = "https://arxiv.org/"
TERMS = re.compile(r"tensor|number.on.forehead|cylinder|threshold gate|circuit lower bound|"
                   r"noncommutative|kronecker|diversit|valiant|asymptotic rank|cluster state|"
                   r"communication complexity|permanent|poincar[eé]|expander graph", re.I)


def sources():
    for query in ('"tensor price"', '"cylinder intersection" OR "number-on-forehead"',
                  '"tensor geometry" OR "arithmetic circuit lower bounds"',
                  '"two-hub" AND (tensor OR circuit)', '"grid" AND "balanced cuts"',
                  '"cylinder intersections" AND tensor', '"tensor price" AND NOF',
                  '"number-on-forehead" AND "tensor rank"', '"tensor price" AND "cut"',
                  '"tensor" AND "monotone" AND "flattening"', '"two-hub" AND "grid"'):
        yield 'DataCite', 'datacite', 'https://api.datacite.org/dois?' + urlencode(
            {'prefix': '10.5281', 'query': query, 'page[size]': 50, 'sort': '-created'})
    for key in ('25337853', '25408854', '24647523', '24837069'):
        yield 'DataCite', 'doi', 'https://api.datacite.org/dois/10.5281/zenodo.' + key
        yield 'Zenodo', 'record', 'https://zenodo.org/api/records/' + key
    for title in ('tensor price', 'number on forehead', 'arithmetic circuit lower bounds',
                  'flattening rank', 'surjectivity of random', 'cylinder intersections'):
        yield 'OpenAIRE', 'openaire', 'https://api.openaire.eu/search/publications?' + urlencode(
            {'title': title, 'size': 35, 'format': 'json'})
    for path in ('openai/math/main/lean/docs/379.md', 'openai/math/main/lean/docs/378.md',
                 'anthropics/formal-math/main/vp-vnp/README.md',
                 'danielweis/list-distinctness-circuits/main/README.md'):
        repo, tail = path.split('/main/')
        yield 'GitHub', 'blob', GH + 'repos/' + repo + '/contents/' + tail
        yield 'GitHub raw', 'head', RAW + path
    yield 'GitHub', 'org', GH + 'orgs/PalomarArchive/repos?sort=updated&per_page=100'
    for term in ('tensor', 'circuit', 'openai--math', 'formal-math'):
        yield 'GitHub', 'find', GH + 'search/repositories?' + urlencode(
            {'q': 'org:PalomarArchive fork:true ' + term, 'per_page': 30})
    yield 'GitHub raw', 'head', RAW + 'PalomarRegistry/PalomarPolicy/main/CONTRIBUTING.md'
    yield 'GitHub raw', 'head', RAW + 'PalomarRegistry/PalomarSubmission/main/toolchains.json'
    for code in ('2610.00577v1', '2611.00954v1', '2612.01884', '2612.02579', '2612.05003'):
        yield 'Hexagon', 'title', HX + code
    for term in ('tensor price', 'number on forehead', 'grid state sum', 'circuit exponent',
                 'cylinder intersection', 'geometric no-ports', 'arithmetic circuits',
                 'square grid', 'forehead', 'two-hub', 'balanced cuts', 'MDS codes',
                 'multiple placements', 'tensor orbit', 'lattice graph', 'partial coloring',
                 'flattening rank', 'Boolean tensor', 'number-on-forehead'):
        yield 'Hexagon', 'works', HX + 'search?' + urlencode({'q': term, 'limit': 50})
    for code in ('2611.38525', '2612.00720', '2612.29936', '2612.20597', '2611.30887',
                 '2612.30968', '2602.11975', '2612.17397', '2012.03883', '1806.00596',
                 '2612.01066', '2612.21418'):
        yield 'arXiv', 'abs', AR + 'abs/' + code
    yield 'arXiv', 'month', AR + 'list/cs.CC/2026-12?show=2000'
    yield 'ECCC', 'eccc', 'https://eccc.weizmann.ac.il/year/2026/'
    yield 'ECCC', 'eccc', 'https://eccc.weizmann.ac.il/'
    for key in ('187','324','359'):
        yield 'ECCC', 'eccc', 'https://eccc.weizmann.ac.il/report/2026/' + key
    for section in ('s/cs-cc', 't/arithmetic-circuits', 't/tensor-rank'):
        yield 'Lemmata', 'lemmata', 'https://lemmata.iol.berlin/' + section


def clean(s):
    return ' '.join(s.split())


def summarize(kind, r):
    if kind in ('datacite', 'doi'):
        obj = r.json()
        rows = obj['data'] if kind == 'datacite' else [obj['data']]
        return dict(total=obj.get('meta', {}).get('total', len(rows)), hits=[
            [row['id'], row['attributes']['titles'][0]['title']] for row in rows])
    if kind == 'record':
        rec = r.json()
        return dict(record=rec['id'], title=rec['metadata']['title'],
                    modified=rec['modified'], doi=rec.get('doi'))
    if kind == 'openaire':
        obj = r.json()['response']
        rows = (obj.get('results') or {}).get('result') or []
        hits = []
        for row in rows if isinstance(rows, list) else [rows]:
            item = row['metadata']['oaf:entity']['oaf:result']
            t = item.get('title', {})
            hits.append((t[0] if isinstance(t, list) else t).get('$', '?'))
        return dict(total=obj['header']['total']['$'], hits=hits)
    if kind in ('blob', 'head'):
        data = r.json() if kind == 'blob' else {}
        raw = base64.b64decode(data['content']) if data else r.content
        return dict(blob=data.get('sha'), title=raw.decode('utf8').splitlines()[0][:125],
                    content_sha256=hashlib.sha256(raw).hexdigest())
    if kind in ('org', 'find'):
        obj = r.json()
        rows = obj if kind == 'org' else obj['items']
        return dict(sample=len(rows), hits=[v['full_name'] for v in rows
                    if kind == 'find' or TERMS.search(v['name']) or 'openai' in v['name']])
    dom = BeautifulSoup(r.content, 'html.parser')
    title = clean(dom.title.get_text(' ')) if dom.title else ''
    if kind == 'title':
        if 'Hexagon' not in title:
            raise ValueError('Unexpected title ' + title)
        return dict(title=title)
    if kind == 'abs':
        h = dom.select_one('.submission-history')
        return dict(title=title, versions=clean(h.get_text(' ')).split('[v1]')[-1].strip()
                    if h else 'unavailable')
    if kind == 'month':
        rows = [(dt.select_one('a[href^="/abs/"]')['href'], clean(dd.get_text(' ')))
                for dt, dd in zip(dom.select('dt'),dom.select('.list-title'))]
    else:
        if 'temporarily unavailable' in dom.get_text(' ',strip=True).lower():
            return dict(status='maintenance', title=title)
        rows = [(a['href'], clean(a.get_text(' '))) for a in dom.select('a[href]')]
        if kind == 'works':
            rows = [(u,s) for u,s in rows if re.fullmatch(r'/\d+\.\d+v\d+',u)
                    and not s.startswith('hexagon:') and s != 'View work']
        if kind == 'lemmata':
            rows = [(u,s) for u,s in rows if u.startswith('/html/')]
    if not rows and kind != 'works':
        raise ValueError('No parsed entries, ' + title)
    return dict(title=title, sample=len(rows), hits=[[u,s] for u,s in rows
                if kind in ('lemmata', 'works') or TERMS.search(s)])


def check(item):
    channel, kind, url = item
    result = dict(channel=channel, url=url, time_utc=now())
    try:
        for attempt in range(2):
            try:
                r = requests.get(url, headers={'User-Agent':'ResearchBibliography/1.0',
                                              'Cache-Control':'no-cache'}, timeout=15)
                if r.status_code not in (502, 503, 504) or attempt:
                    break
            except (requests.Timeout, requests.ConnectionError):
                if attempt:
                    raise
            time.sleep(2)
        result.update(http=r.status_code, date=r.headers.get('Date'),
                      sha256=hashlib.sha256(r.content).hexdigest())
        r.raise_for_status()
        result.update(status='parsed')
        result.update(summarize(kind, r))
    except Exception as exc:
        result.update(status='error', reason=str(exc)[:180])
    return result


def now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


if __name__ == '__main__':
    if len(sys.argv) not in (2,4) or not re.fullmatch(r'[A-Za-z0-9_-]+',sys.argv[1]):
        raise SystemExit('Pass a fresh alphanumeric output label.')
    dest = Path(__file__).with_name(sys.argv[1]+'.json')
    if dest.exists():
        raise SystemExit('Choose another label to preserve the previous record.')
    started = now()
    todo = list(sources())
    if len(sys.argv)==4:
        if sys.argv[2]!='--retry' or not re.fullmatch(r'[A-Za-z0-9_-]+',sys.argv[3]):
            raise SystemExit('Use --retry PREVIOUS_LABEL.')
        prev=json.loads(dest.with_name(sys.argv[3]+'.json').read_text('utf8'))
        failed={row['url'] for row in prev['checks'] if row['status']=='error'}
        todo=[item for item in todo if item[2] in failed]
        if not failed or len(failed)!=len(todo):
            raise SystemExit('No failed requests, or the source definitions changed.')
    def group(ch):
        results = []
        for item in todo:
            if item[0] == ch:
                results.append(check(item))
                time.sleep(1.2 if ch in ('arXiv', 'GitHub') else 0.3)
        return results
    with ThreadPoolExecutor(6) as pool:
        checks = sum(pool.map(group, dict.fromkeys(item[0] for item in todo)), [])
    obj = dict(start_utc=started, end_utc=now(), checks=checks)
    dest.write_text(json.dumps(obj, indent=2,ensure_ascii=False)+'\n', encoding='utf8')
    for row in checks:
        print(row['channel'],row.get('http'),row['status'],len(row.get('hits',[])),
              row.get('reason','')[:50])
