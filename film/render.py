"""Render the Blood timeline with the Musubi knot, captions and voice."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess as sp
import sys
from html import escape

logo = Path('mark.svg').read_bytes().strip()
def knot(x, y, size):
    return logo.replace(b'width="1000" height="1000"',
                        f'x="{x}" y="{y}" width="{size}" height="{size}"'.encode())

cues = [line.split('\t') for line in Path('captions.tsv').read_text().splitlines()]

def raster(item):
    index, frame = item
    frame = frame.replace(b'<!--mark-->', knot(502, 105, 276)).replace(b'<!--badge-->', knot(33, 15, 80))
    line = next((text for start,text in reversed(cues) if float(start)*24 <= index), '')
    caption = f'<text x="640" y="672" font-size="41" text-anchor="middle" fill="#fffaf2">{escape(line)}</text>'
    frame = frame.replace(b'</svg>\n', b'</svg>').removesuffix(b'</svg>') + caption.encode() + b'</svg>'
    return sp.run(['rsvg-convert'],input=frame,stdout=sp.PIPE,check=True).stdout

if __name__ == '__main__':
    frames = sp.check_output([sys.argv[1]]).splitlines()
    assert len(frames)==1152 and all(f.endswith(b'</svg>') for f in frames)
    cmd = ['ffmpeg','-v','error','-n','-f','image2pipe','-framerate','24','-vcodec','png','-i','-',
           '-i','narration.wav','-af','aformat=channel_layouts=mono,loudnorm=I=-16:TP=-3:LRA=7','-ac','1','-ar','48000',
           '-c:a','aac','-b:a','96k','-pix_fmt','yuv420p','-c:v','libx264','-crf','22','-movflags','+faststart',sys.argv[2]]
    with ThreadPoolExecutor(6) as pool, sp.Popen(cmd,stdin=sp.PIPE) as ff:
        for png in pool.map(raster,enumerate(frames)):
            ff.stdin.write(png)
        ff.stdin.close()
        assert ff.wait()==0
