import fitz, glob,sys
d=fitz.open(glob.glob('sources/*/*.pdf')[0])
if sys.argv[1]=='list':
 print(d.get_toc()[:15])
else:
 for i in sys.argv[2:]:
  pg=d[int(i)-1]
  p=pg.get_pixmap(matrix=fitz.Matrix(float(sys.argv[1])/pg.rect.width,float(sys.argv[1])/pg.rect.width))
  p.save(f'check/p{i}.png')
