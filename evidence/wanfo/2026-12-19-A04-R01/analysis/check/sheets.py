import fitz, glob,sys
d=fitz.open(glob.glob('sources/*/*.pdf')[0])
for i in sys.argv[2:]:
 pg=d[int(i)-1]; sc=float(sys.argv[1])/pg.rect.height
 pix=pg.get_pixmap(matrix=fitz.Matrix(sc,sc).prerotate(90))
 pix.save(f'check/s{i}.png')
