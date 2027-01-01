"""Check GLB v2 header/chunks and report declared texture/mesh counts. Not a full glTF validator."""
import argparse
import json
import struct
from pathlib import Path

def inspect(path):
    size=path.stat().st_size
    with path.open('rb') as f:
        header=f.read(12)
        if len(header)!=12: raise ValueError("Truncated GLB header")
        magic,version,length=struct.unpack('<4sII',header)
        if magic!=b'glTF' or version!=2 or length!=size: raise ValueError("Invalid GLB header or length")
        chunk_index=0; document=None; binary_size=0
        while f.tell()<size:
            raw=f.read(8)
            if len(raw)!=8: raise ValueError("Truncated chunk header")
            count,kind=struct.unpack('<I4s',raw)
            if count%4 or count>size-f.tell(): raise ValueError("Invalid chunk length")
            if chunk_index==0 and kind!=b'JSON': raise ValueError("First chunk must be JSON")
            if kind==b'JSON':
                if document is not None or count>32*1024*1024: raise ValueError("Duplicate or oversized JSON chunk")
                document=json.loads(f.read(count).decode('utf-8'))
            elif kind==b'BIN\0':
                if binary_size or chunk_index!=1: raise ValueError("Unexpected BIN chunk")
                binary_size=count;f.seek(count,1)
            else: f.seek(count,1)
            chunk_index+=1
        if not isinstance(document,dict) or document.get('asset',{}).get('version')!='2.0': raise ValueError("Missing glTF 2.0 asset")
        return dict(bytes=size,binaryBytes=binary_size,meshes=len(document.get('meshes',[])),textures=len(document.get('textures',[])),animations=len(document.get('animations',[])),extensions=document.get('extensionsUsed',[]))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path',type=Path)
    args=parser.parse_args()
    try: print(json.dumps(inspect(args.path),indent=2))
    except (OSError,ValueError,TypeError,AttributeError) as e: parser.exit(1,str(e)+'\n')
