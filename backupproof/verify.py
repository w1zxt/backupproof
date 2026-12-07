import hashlib
import stat
import zipfile
from pathlib import PurePosixPath

def verify(path, max_total=2_000_000_000):
    entries={}
    with zipfile.ZipFile(path) as archive:
        infos=archive.infolist()
        if len(infos)>100000 or sum(i.file_size for i in infos)>max_total:
            raise ValueError('Archive exceeds limits')
        for info in infos:
            name=info.filename
            p=PurePosixPath(name.replace(chr(92),'/'))
            if p.is_absolute() or '..' in p.parts or ':' in name or chr(92) in name or stat.S_ISLNK(info.external_attr>>16):
                raise ValueError('Unsafe archive member')
            if info.is_dir():
                continue
            if name in entries:
                raise ValueError('Duplicate member')
            h=hashlib.sha256()
            with archive.open(info) as stream:
                size=0
                while chunk:=stream.read(65536):
                    size+=len(chunk)
                    if size>info.file_size:
                        raise ValueError('Size mismatch')
                    h.update(chunk)
            if size!=info.file_size:
                raise ValueError('Size mismatch')
            entries[name]={'size':size,'sha256':h.hexdigest()}
    return entries

def compare(previous,current):
    return {'missing':sorted(previous.keys()-current.keys()),'added':sorted(current.keys()-previous.keys()),
            'changed':sorted(k for k in previous.keys()&current.keys() if previous[k]!=current[k])}
