"""Clean build of the local trusted modules. No downloaded dependencies."""
from pathlib import Path
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile

base = Path(__file__).resolve().parent
local = base.parents[2]/'.local'/'lean-4.36.0-windows'/'bin'
bin_dir = Path(os.environ.get('LEAN_BIN',local))
if not bin_dir.is_dir():
    bin_dir = Path(shutil.which('lean') or 'missing').resolve().parent
env = dict(os.environ)
env['PATH'] = str(bin_dir)+os.pathsep+env['PATH']
env.pop('LEAN_PATH',None)
env.pop('LEAN_SRC_PATH',None)
cfg = json.loads((base/'comparator.json').read_text('utf8'))
names = cfg['theorem_names']
modules = [cfg['challenge_module'],cfg['solution_module']]
assert modules == ['Challenge','Solution']
permitted = ['propext','Quot.sound','Classical.choice']
assert cfg['permitted_axioms']==permitted
assert len(names)==len(set(names))>0
primitives = """Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd Nat.div Nat.mod Nat.beq Nat.ble
Nat.land Nat.lor Nat.xor Nat.shiftLeft Nat.shiftRight String.ofList Char.ofNat
List eagerReduce Nat String String.mk Char optParam autoParam semiOutParam outParam""".split()
targets = ['Quot','Quot.mk','Quot.lift','Quot.ind']+names+permitted+primitives


def launch(binary,*args,output=None):
    exe = bin_dir/(binary+('.exe' if os.name=='nt' else ''))
    res = subprocess.run([str(exe),*map(str,args)],cwd=tmp,env=env,timeout=140,
                         stdout=output or subprocess.PIPE,stderr=subprocess.PIPE,
                         stdin=subprocess.DEVNULL)
    msg = ((res.stdout or b'')+res.stderr).decode('utf8','replace').strip()
    if msg:
        print(msg.replace(str(tmp),'<build>')[:3500])
    if res.returncode:
        raise SystemExit(f"{binary} exited {res.returncode}")
    return msg


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Checks require assertions')
    with tempfile.TemporaryDirectory(prefix='price09-') as folder:
        tmp=Path(folder)
        files = ['lakefile.toml','lean-toolchain','CompareLocal.lean','comparator.json']
        for m in modules:
            src=(base/(m+'.lean')).read_text('utf8')
            assert src.startswith('module\n') and src.count('\n')<1000 and len(src.encode())<102400
            assert not re.search(r'\b(sorry|admit|axiom|unsafe|partial|native_decide|sorryAx)\b',src)
            assert ['PriceBarrier.'+t for t in re.findall(r'public theorem (\w+)',src)]==names
            files.append(m+'.lean')
        for name in files:
            shutil.copyfile(base/name,tmp/name)
        assert 'version 4.36.0,' in launch('lean','--version')
        launch('lake','--no-ansi','--wfail','build')
        for m in modules:
            path=tmp/(m+'.ndjson')
            with path.open('wb') as f:
                launch('lake','env','leanexport',m,'--',*targets,output=f)
            print(m,'export',path.stat().st_size,'bytes SHA256',hashlib.sha256(path.read_bytes()).hexdigest())
        lake_dll = bin_dir/'libLake_shared.dll'
        load_args = [f'--load-dynlib={lake_dll}'] if lake_dll.exists() else []
        launch('lean',*load_args,'--run','CompareLocal.lean',*names)
        report = 'module\nimport Solution\n'+''.join('#print axioms '+n+'\n' for n in names)
        (tmp/'Report.lean').write_text(report,encoding='utf8')
        msg=launch('lake','env','lean','Report.lean')
        assert all(n in msg for n in names) and 'sorryAx' not in msg
        sol=tmp/'Solution.ndjson'
        nanoconfig={'use_stdin':False,'export_file_path':str(sol),'permitted_axioms':permitted,
                    'unpermitted_axiom_hard_error':True,'num_threads':2,'nat_extension':True,
                    'string_extension':True}
        (tmp/'nanoda.json').write_text(json.dumps(nanoconfig),encoding='utf8')
        for tool,args in [('leanchecker',['--silent','--from-export',sol]),
                          ('leanchecker-paranoid',['--silent','--from-export',sol]),
                          ('lean4lean',['--import',sol]),('nanoda_bin',['nanoda.json']),
                          ('con-leche',[sol]),('con-ron',[sol])]:
            launch(tool,*args)
            print(tool,'PASS')
        print('PASS. Local comparison and replays only.')
