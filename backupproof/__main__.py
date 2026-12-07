import argparse,json,zipfile
from pathlib import Path
from .verify import verify,compare

def main():
    p=argparse.ArgumentParser()
    p.add_argument('archive',type=Path)
    p.add_argument('--manifest',type=Path)
    p.add_argument('--compare',type=Path)
    a=p.parse_args()
    try:
        entries=verify(a.archive)
        if a.manifest:
            with a.manifest.open('x',encoding='utf-8') as f:
                json.dump(entries,f,indent=2)
        result=compare(json.loads(a.compare.read_text()),entries) if a.compare else {'verified_files':len(entries)}
        print(json.dumps(result,indent=2))
        return int(bool(a.compare and any(result.values())))
    except (OSError,ValueError,RuntimeError,zipfile.BadZipFile) as e:
        p.exit(2,str(e)+'\n')
if __name__=='__main__':
    raise SystemExit(main())
