"""Recover the five figure extracts embedded in the report, for local re-plotting."""
from pathlib import Path
import fitz
def ensure_scans():
 dst=Path('../scan');dst.mkdir(exist_ok=True)
 srcs={(1357,780):'c73_417.png',(1430,700):'c334_1330.png',(1430,695):'c334_2145.png',(1342,939):'c122_135.png',(941,1039):'c126_135.png'}
 if all((dst/k).is_file() for k in srcs.values()):return
 with fitz.open('../Wanfo_A02_Check.pdf') as d:
  for p in d:
   for im in p.get_images():
    name=srcs.get(tuple(im[2:4]))
    if name and not (dst/name).is_file():fitz.Pixmap(d,im[0]).save(dst/name)
 assert all((dst/k).is_file()for k in srcs.values())
if __name__=='__main__':ensure_scans()
