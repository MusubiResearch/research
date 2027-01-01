"""Run in kin-film after building the Blood executable."""
from pathlib import Path
from html import escape
import subprocess as sp
import sys, textwrap, cairo, gi
from concurrent.futures import ThreadPoolExecutor
gi.require_version("Rsvg","2.0")
from gi.repository import Rsvg
logo = Path("mark.svg").read_bytes().strip()
def knot(x,y,n):
    return logo.replace(b'width="1000" height="1000"',f'x="{x}" y="{y}" width="{n}" height="{n}"'.encode())

cues=[l.split("\t") for l in Path("captions.tsv").read_text().splitlines()]
def render(item):
    i,s=item
    s=s.replace(b"<!--mark-->",knot(502,105,276)).replace(b"<!--badge-->",knot(33,13,77))
    line=next((text for t,text in reversed(cues) if i>=24*float(t)),"")
    lines=textwrap.wrap(line,54)
    assert len(lines)<=2
    cap="".join(f'<text x="640" y="{659+38*j-17*(len(lines)-1)}" font-size="32" fill="#fffaf1" text-anchor="middle">{escape(part)}</text>' for j,part in enumerate(lines))
    svg=s.removesuffix(b'</svg>')+cap.encode()+b'</svg>'
    surface=cairo.ImageSurface(cairo.FORMAT_ARGB32,1280,720)
    box=Rsvg.Rectangle(); box.width=1280; box.height=720
    Rsvg.Handle.new_from_data(svg).render_document(cairo.Context(surface),box)
    return surface
if __name__=="__main__":
    frames=sp.check_output([sys.argv[1]]).splitlines()
    assert len(frames)==4320
    cmd=['ffmpeg','-loglevel','error','-n','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-framerate','24','-i','-','-i','voice.m4a','-c:a','copy','-c:v','libx264','-threads','6','-crf','24','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[2]]
    with ThreadPoolExecutor(4) as pool, sp.Popen(cmd,stdin=sp.PIPE) as ff:
        for surf in pool.map(render,enumerate(frames),buffersize=10):
            ff.stdin.write(surf.get_data())
        ff.stdin.close()
        assert ff.wait()==0
