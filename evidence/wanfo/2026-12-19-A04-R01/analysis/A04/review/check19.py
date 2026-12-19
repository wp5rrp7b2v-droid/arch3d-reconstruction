exec(open("scan.py").read().split("for k in")[0])
import glob,fitz
im=extract(fitz.open(glob.glob('../../sources/*/*.pdf')[0]),302).transpose(Image.Transpose.ROTATE_270)
im.crop((1250,0,1900,490)).save("plan.png")
im.crop((1240,1190,1860,1740)).save("plan2.png")
im.crop((490,440,1050,1060)).save("front.png")
