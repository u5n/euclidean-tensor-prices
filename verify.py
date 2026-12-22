"""Verify the release offline. Only --replay runs the three check bundles and Lean."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import argparse
import zipfile
import json
import os
import re
import subprocess
import sys
import tomllib

import pymupdf
import yaml

ROOT = Path(__file__).resolve().parent
DIRS = ['01_nof','02_grid','04_lean','audit','paper_grid','paper_nof','release','grid_checks']
HUMAN = 'Haozun Huang'
ORCID = '0009-0001-3656-0400'
MIT_SHA256 = 'dc3b2db56856636ef241153c328edee6afa4a868be9e5691c4ecedda92305e73'
PRESERVED = {
    'Challenge.lean': '0f0f0f08e08ea2e47d49aed8fb0256315c560816038e87f0e8a55f5063aa231e',
    'Solution.lean': '581be996723409ac88db3e30d674e58a4ddd1304fad6c8e0797f38f5e4a4f728',
    'CompareLocal.lean': '7a38b74fc19dd666bdfa0264c5013e7f59fa3e86da1554a1b2e35a4ae792de10',
    'run.log': '364f5b4b67e9a2825970e8e91fc540ad2a64250a6ad6cc3273c31450a14f4bc5',
}


def hashes(folder):
    mf = folder/'MANIFEST.sha256'
    seen=set()
    for line in mf.read_text('utf8').splitlines():
        value,rel=line.split('  ',1)
        file = folder/rel
        if rel in seen or not file.resolve().is_relative_to(folder) or file.is_symlink():
            raise ValueError('Unsafe or repeated manifest entry '+rel)
        seen.add(rel)
        if sha256(file.read_bytes()).hexdigest()!=value:
            raise ValueError('Hash mismatch for '+rel)
    print(f"{folder.name}   {len(seen)} hashes OK")
    return seen


def evidence(labels):
    folder = ROOT/'audit'
    def records(tag):
        return {r['url']:r for r in json.loads((folder/(tag+'.json')).read_text('utf8'))['checks']}
    start,end,retry=map(records,labels)
    assert set(retry)=={k for k,v in end.items() if v['status']=='error'}
    end.update(retry)
    for rows in [start,end]:
        assert all(r['status']==('maintenance' if r['channel']=='ECCC' else 'parsed')
                   for r in rows.values())
        assert {'DataCite','OpenAIRE','GitHub','Hexagon','arXiv','ECCC','Lemmata'}<={
            r['channel'] for r in rows.values()}
        assert all(re.fullmatch('[0-9a-f]{64}',v['sha256']) for v in rows.values())
        print('Recorded coverage',dict(Counter(r['status'] for r in rows.values())))
    assert start.keys()<=end.keys()
    for url,row in start.items():
        for key in ('blob','content_sha256','versions','modified'):
            if key in row:
                assert row[key]==end[url][key],url
    if labels[0]=='review_open':
        links=json.loads((folder/'connector.json').read_text('utf8'))['records']
        assert len(links)==4
        for item in links:
            repo,path=item['repository_full_name'],item['path']
            api=f'https://api.github.com/repos/{repo}/contents/{path}'
            raw=f'https://raw.githubusercontent.com/{repo}/main/{path}'
            assert not item['error'] and start[api]['blob']==item['blob']==end[api]['blob']
            assert end[api]['content_sha256']==end[raw]['content_sha256']
        print('Four additional connector blob comparisons passed.')
    print('Pinned document metadata and versions agree. ECCC maintenance is recorded.')


def replay(name):
    cwd = ROOT/name
    env = dict(os.environ,PYTHONIOENCODING='utf-8')
    r = subprocess.run([sys.executable,'-B','check.py'],cwd=cwd,env=env,
                       stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding='utf8')
    print(r.stdout)
    r.check_returncode()
    old=(cwd/'run.log').read_text('utf8').splitlines()
    if name!='04_lean':
        assert r.stdout.strip().splitlines()==old[1:-1], name
    else:
        names=json.loads((cwd/'comparator.json').read_text('utf8'))['theorem_names']
        assert len(names)==27
        for msg in [f'Lake.Check.compareAt passed for {len(names)} targets',
                    'Lake.Check.checkAxioms passed', 'leanchecker PASS',
                    'leanchecker-paranoid PASS','lean4lean PASS','nanoda_bin PASS',
                    'con-leche PASS','con-ron PASS']:
            assert msg in r.stdout
        for name in names:
            assert f"'{name}'" in r.stdout


def documents(global_files):
    for rel in sorted(global_files):
        src=ROOT/rel
        if src.suffix!='.md':
            continue
        body=src.read_text('utf8')
        assert body.count('$$')%2==0, rel
        for link in re.findall(r'\]\(([^ )]+)\)',body):
            if link.startswith(('https://','http://','#')):
                continue
            target=(src.parent/link.split('#')[0]).resolve()
            assert target.relative_to(ROOT).as_posix() in global_files,(rel,link)
    audit=(ROOT/'02_grid'/'review.md').read_text('utf8')
    assert sha256((ROOT/'02_grid'/'limits.md').read_bytes()).hexdigest() in audit
    print('Local links and numbered audit source verified.')


def read_yaml(path):
    """Load one mapping, rejecting duplicate keys and implicit merges."""
    class UniqueLoader(yaml.SafeLoader):
        def construct_mapping(self, node, deep=False):
            keys = set()
            for key, _ in node.value:
                if key.tag == 'tag:yaml.org,2002:merge' or key.value in keys:
                    raise ValueError(f"{path}: duplicate key or merge at {key.start_mark}")
                keys.add(key.value)
            return super().construct_mapping(node, deep=deep)

    result = yaml.load(path.read_text('utf8'), Loader=UniqueLoader)
    assert isinstance(result, dict), path
    return result


def check_papers():
    targets = json.loads((ROOT/'04_lean/comparator.json').read_text('utf8'))['theorem_names']
    coverage = set()
    titles = []
    for folder, required in [
        ('paper_grid', tuple('Theorem '+x+' (' for x in 'ABCDEFG')),
        ('paper_nof', ('Theorem A', 'Theorem C', 'Theorem D', 'Theorem E ',
                       'Theorem E+', '19,321', '0xdda1494c73cf256d')),
    ]:
        tex = (ROOT/folder/'main.tex').read_text('utf8')
        pdf = ROOT/folder/'main.pdf'
        assert pdf.stat().st_size > 0 and pdf.read_bytes().startswith(b'%PDF-'), pdf
        assert pdf.read_bytes().rstrip().endswith(b'%%EOF'), pdf
        assert r'\begin{document}' in tex and r'\end{document}' in tex
        assert 'OpenAI Codex' in tex and ORCID in tex and HUMAN in tex
        keys = re.findall(r'\\bibitem\{([^}]+)\}', tex)
        assert len(keys) == len(set(keys)) > 0
        for group in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}', tex):
            assert set(group.split(',')) <= set(keys), group
        assert set(re.findall(r'\\(?:eq)?ref\{([^}]+)\}', tex)) <= set(
            re.findall(r'\\label\{([^}]+)\}', tex))
        for name in targets:
            local = name.rsplit('.', 1)[-1].replace('_', r'\_')
            if r'\texttt{' + local + '}' in tex:
                coverage.add(name)
        with pymupdf.open(pdf) as doc:
            assert not doc.is_repaired and not doc.needs_pass, pdf
            assert len(doc)==(32 if folder=='paper_grid' else 22), (pdf, len(doc))
            assert doc.metadata['author'] == HUMAN and doc.get_toc(), pdf
            title = doc.metadata['title']
            assert title and 'pdftitle={' + title + '}' in tex.replace(r'\textemdash{}','—')
            titles.append(title)
            texts = []
            for page in doc:
                body = page.get_text()
                assert len(body.strip()) > 100, (pdf, page.number+1)
                assert all(0 <= b[0] <= b[2] <= page.rect.width and
                           0 <= b[1] <= b[3] <= page.rect.height
                           for b in page.get_text('blocks')), (pdf, page.number+1)
                texts.append(body)
            body = ' '.join(' '.join(texts).split())
            assert '??' not in body and '\ufffd' not in body, pdf
            for tag in (*required, HUMAN, ORCID, 'OpenAI Codex', 'References'):
                assert tag in body, (pdf, tag)
            print(f'{folder}   {len(doc)} pages, {len(keys)} references, PDF and TeX OK')
    assert coverage == set(targets), sorted(set(targets)-coverage)
    assert titles[0] != titles[1]
    return titles


def metadata(titles):
    historical=['Sharp Two-Hub Euclidean Tensor-Price Ceilings on Planar Lattices', titles[1]]
    lean = ROOT/'04_lean'
    fp = lean/'formalization.yaml'
    assert 0 < fp.stat().st_size <= 256*1024
    data = read_yaml(fp)
    assert data['version'] == 'v0.4'
    project = data['project']
    assert project['authors'] == project['responsible_maintainers'] == [HUMAN]
    assert project['license'] == 'MIT'
    for key, limit in [('name', 300), ('description', 10000)]:
        val = project[key]
        assert isinstance(val, str) and val.strip() and len(val) <= limit
    assert data['classification']['arxiv'] == ['cs.CC', 'math.CO']
    assert data['classification']['msc2020'] == ['68Q17', '05C40']
    methods = data['automation']['methods']
    assert methods and all(m['method'].strip() for m in methods)
    assert data['review']['status'] == 'unchecked'
    assert data['status']['sorry_count'] == data['status']['sorry_in_definitions'] == 0
    sources = data['sources']
    assert sources and all(s['title'].strip() and s['relationship'] in
        {'formalizes','adapts','independently-proves','background','other'} and
        s.get('type') in {None,'paper','book','web discussion','folklore','other'}
        for s in sources)
    assert any(s.get('id','').endswith('/openai/math/blob/main/lean/docs/379.md')
               for s in sources)
    for folder, title in zip(('paper_grid','paper_nof'), historical):
        assert any(s['title'] == title and s['relationship'] == 'formalizes' and
                   (lean/s['id']).resolve() == ROOT/folder/'main.pdf' for s in sources)
    for s in sources:
        loc = s.get('id','')
        if loc and not loc.startswith('https://'):
            dest = (lean/loc).resolve()
            assert dest.is_relative_to(ROOT) and dest.is_file()
    for directory in (ROOT, lean):
        lic = directory/'LICENSE'
        assert {p.name for p in directory.iterdir() if re.fullmatch(
            r'(LICENSE|LICENCE|COPYING|UNLICENSE|OFL)(\.(md|markdown|txt))?',
            p.name, re.I)} == {'LICENSE'}
        assert sha256(lic.read_bytes()).hexdigest() == MIT_SHA256, lic
        assert 'Copyright (c) 2026 ' + HUMAN in lic.read_text('utf8')
        cff = read_yaml(directory/'CITATION.cff')
        assert cff['cff-version'] == '1.2.0' and cff['license'] == 'MIT'
        assert cff['authors'] == [{'given-names':'Haozun','family-names':'Huang',
                                    'orcid':'https://orcid.org/'+ORCID}]
        assert [ref['title'] for ref in cff['references']] == (historical if directory==lean else titles)
        if directory == lean:
            assert cff['title'] == project['name']
    pack = (ROOT/'release/SUBMISSION_PACK.md').read_text('utf8')
    for value in (*titles, project['name'], HUMAN, ORCID, 'GitHub', 'MIT', 'OpenAI'):
        assert value in pack, value
    print('Human metadata, v0.4 source links, MIT licenses, CFF and release text OK')


def lean_record():
    """Check a historical run without invoking a build or any proof checker."""
    lean = ROOT/'04_lean'
    for name, digest in PRESERVED.items():
        assert sha256((lean/name).read_bytes()).hexdigest() == digest, name
    assert (lean/'lean-toolchain').read_text('utf8').strip() == 'leanprover/lean4:v4.36.0'
    lake = tomllib.loads((lean/'lakefile.toml').read_text('utf8'))
    assert lake['defaultTargets'] == ['Challenge', 'Solution'] and not lake.get('require')
    lock = json.loads((lean/'lake-manifest.json').read_text('utf8'))
    assert lock['name'] == lake['name'] and lock['packages'] == []
    cfg = json.loads((lean/'comparator.json').read_text('utf8'))
    assert (cfg['challenge_module'], cfg['solution_module']) == ('Challenge', 'Solution')
    names = cfg['theorem_names']
    assert len(names) == len(set(names)) == 27
    assert set(cfg['permitted_axioms']) == {'propext', 'Quot.sound', 'Classical.choice'}
    for path in ROOT.rglob('*.lean'):
        src = path.read_text('utf8')
        assert not path.is_symlink() and src.startswith('module\n')
        assert len(src.splitlines()) <= 10000
        if path.name in ('Challenge.lean','Solution.lean'):
            assert re.findall(r'^(?:public )?import (.+)$', src, re.M) == ['Init']
            assert not re.search(r'\b(?:sorry|admit|axiom|native_decide)\b', src)
            assert {'PriceBarrier.'+n for n in re.findall(
                r'^public theorem (\w+)', src, re.M)} == set(names)
    challenge = lean/'Challenge.lean'
    lines = len(challenge.read_text('utf8').splitlines())
    size = challenge.stat().st_size
    assert lines <= 1000 and size <= 100*1024
    if lines > 300 or size > 32*1024:
        print(f'Palomar advisory   Challenge has {lines} lines and {size} bytes, within hard limits')
    log = (lean/'run.log').read_text('utf8')
    for marker in ('Lake.Check.compareAt passed for 27 targets', 'Lake.Check.checkAxioms passed',
                   'leanchecker PASS', 'leanchecker-paranoid PASS', 'lean4lean PASS',
                   'nanoda_bin PASS', 'con-leche PASS', 'con-ron PASS'):
        assert marker in log, marker
    assert all("'"+name+"'" in log for name in names)
    print('27 mapped targets, 3 original Lean files and 6-checker log preserved, no Lean run')



def edition_checks():
    rel = ROOT/'release'
    paper = ROOT/'paper_grid'
    names = ['01-Grid-Prices-2.1.0.pdf','02-Grid-Prices-2.1.0-source.zip',
             '03-Grid-Prices-2.1.0.tex','Grid-Prices-2.1.0.json','build-report.json',
             'SUBMISSION_PACK.md','ACCEPTANCE.md','REFERENCES.md']
    assert (ROOT/'SHA256SUMS').read_bytes() == (ROOT/'MANIFEST.sha256').read_bytes()
    checks = (rel/'SHA256SUMS').read_text('ascii').splitlines()
    assert checks == [sha256((rel/n).read_bytes()).hexdigest()+'  '+n for n in names]
    for i, f in [(0,'main.pdf'),(2,'main.tex')]:
        assert (rel/names[i]).read_bytes() == (paper/f).read_bytes()
    tex=(paper/'main.tex').read_text('ascii')
    assert all(tex.count(s)==1 for s in (r'\usepackage[T1]{fontenc}',r'\subjclass[2020]',
        r'\heading{External inputs and conventions}',r'\heading{Proof architecture}',
        r'\section{Verification and acknowledgments}',r'\heading{Version note}'))
    assert not re.search(r'\\(?:input|include|includegraphics|bibliography)\b|fontspec|unicode-math',tex)
    assert not re.search(r'\b(?:round [1-5]|v[123]|D[124]|track|pillar|sprint|phase|audit|patch|TODO|FIXME)\b',tex,re.I)
    bib=tex.split(r'\begin{thebibliography}')[1]
    urls=re.findall(r'\\href\{([^}]+)\}',bib)
    assert len(set(urls))==len(urls)==16 and bib.count(r'\bibitem{')==15
    assert sum(bool(re.fullmatch(r'https://hexagonmath\.org/abs/\d{4}\.\d{5}v\d+',u)) for u in urls)==5
    assert sum(bool(re.fullmatch(r'https://arxiv\.org/abs/\d{4}\.\d{5}v\d+',u)) for u in urls)==2
    assert sum(bool(re.search(r'github\.com/.+/(tree|blob)/[0-9a-f]{40}/',u)) for u in urls)==5
    assert {u.split('.')[-1] for u in urls if 'doi.org' in u}=={'24647523','25337854','25408854','25513070'}
    assert all(u in (rel/'REFERENCES.md').read_text('utf8') for u in urls)
    report=json.loads((rel/'build-report.json').read_text('utf8'))
    meta=json.loads((rel/names[3]).read_text('utf8'))
    assert meta['doi']=='10.5281/zenodo.25536683' and meta['version']=='2.1.0'
    assert meta['human_understanding']=='some' and meta['authorship_mode']=='no-human-author-claimed'
    assert meta['files']==names[:2] and meta['default_preview']==names[0]
    assert meta['doi'] in (ROOT/'README.md').read_text('utf8') and meta['doi'] in (ROOT/'CITATION.cff').read_text('utf8')
    with pymupdf.open(paper/'main.pdf') as doc:
        assert set(re.findall(r'\\href\{([^}]+)\}',tex))=={l['uri'] for p in doc for l in p.get_links() if 'uri' in l}
        assert len(doc)==report['pages']==32 and len(report['statement_pages'])==7
        for k,p in report['statement_pages'].values():
            dest = 'thm.'+str(ord(k)-64)
            assert 'Theorem '+k+' (' in doc[p-1].get_text() and doc.resolve_names()[dest]['page']==p-1
    with zipfile.ZipFile(rel/names[1]) as z:
        entries=z.namelist()
        assert len(entries)==len(set(entries))==17 and entries[:2]==['main.pdf','main.tex']
        assert all(re.fullmatch(r'(?:scripts/|audit/)?[A-Za-z0-9_.-]+',n)
                   and '..' not in n and '.git' not in n and not n.lower().endswith('.zip') for n in entries)
        assert z.read('main.pdf')==(paper/'main.pdf').read_bytes()
        assert z.read('main.tex')==(paper/'main.tex').read_bytes()
        assert z.read('build-report.json')==(rel/'build-report.json').read_bytes()
        assert z.read('MANIFEST.sha256').decode('ascii').splitlines()==[
            sha256(z.read(n)).hexdigest()+'  '+n for n in entries if n!='MANIFEST.sha256']
        assert json.loads(z.read('metadata.json'))==dict(
            {k:v for k,v in meta.items() if k not in ('github_commit','github_url')},status='release')
    print('Grid 2.1.0 PDF, source, theorem destinations, bibliography and both checksum lists OK')


def grid_checks():
    report = json.loads((ROOT/'release/build-report.json').read_text('utf8'))
    assert report['pages']==32 and not any(report['final_log_counts'].values())
    for name,key in [('main.pdf','pdf_sha256'),('main.tex','source_sha256')]:
        assert sha256((ROOT/'paper_grid'/name).read_bytes()).hexdigest()==report[key]
    checks = ROOT/'grid_checks'
    with zipfile.ZipFile(ROOT/'release/02-Grid-Prices-2.1.0-source.zip') as z:
        assert z.testzip() is None and z.read('main.tex')==(ROOT/'paper_grid/main.tex').read_bytes()
        for name in ['real_capacity','lists_trees','slabs_and_metrics','stress']:
            assert z.read('scripts/'+name+'.py')==(checks/(name+'.py')).read_bytes()
            expected=checks/(name+'.txt')
            assert z.read('audit/'+name+'.txt')==expected.read_bytes()
            run=subprocess.run([sys.executable,'-B',name+'.py'],cwd=checks,check=True,
                               env=dict(os.environ,PYTHONIOENCODING='utf-8'),
                               capture_output=True,encoding='utf8')
            assert run.stdout==expected.read_text('utf8'),name
            print(name,'PASS')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay',action='store_true')
    parser.add_argument('--require-zip',action='store_true',help='The source ZIP is checked even when this option is omitted.')
    options=parser.parse_args()
    global_files=hashes(ROOT)
    expected = {'README.md','verify.py','LICENSE','CITATION.cff','.gitattributes',
                '.github/workflows/palomar.yml'}
    for d in DIRS:
        files=hashes(ROOT/d)
        assert len(files)+1<=25
        expected.update(d+'/'+s for s in files|{'MANIFEST.sha256'})
        assert files == {p.name for p in (ROOT/d).iterdir()
                         if p.is_file() and p.name != 'MANIFEST.sha256'}, d
    assert global_files == expected, sorted(global_files ^ expected)
    titles = check_papers()
    grid_checks()
    edition_checks()
    metadata(titles)
    lean_record()
    for name in DIRS[:3]:
        assert (ROOT/name/'run.log').read_text('utf8').splitlines()[-1].startswith('Exit 0 ')
    documents(global_files)
    evidence(('opening','closing','retry'))
    evidence(('review_open','review_close','review_retry'))
    if options.replay:
        for name in DIRS[:3]:
            replay(name)
    print('PASS')
