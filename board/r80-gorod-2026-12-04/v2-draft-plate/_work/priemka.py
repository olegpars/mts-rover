# крупно ровер в окне 53-90: 12 кадров подряд для каждого драфта; плюс лист общий
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
def frames(mp4,tag):
    d=f'fr_{tag}'; os.makedirs(d,exist_ok=True)
    if len(os.listdir(d))<97: subprocess.run(['ffmpeg','-y','-loglevel','error','-i',mp4,f'{d}/f%03d.png'])
    return lambda i:f'{d}/f{i+1:03d}.png'
