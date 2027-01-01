"""Pipe Blood's SVG frames through librsvg to an H.264 MP4."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess as sp
import sys

def raster(frame):
    return sp.run(['rsvg-convert'],input=frame.replace(b'<!--mark-->',mark),stdout=sp.PIPE,check=True).stdout

if __name__ == '__main__':
    mark=Path('mark.svg').read_bytes().strip().replace(b'width="1000" height="1000"',b'x="68" y="26" width="80" height="80"')
    frames=sp.check_output([sys.argv[1]]).splitlines()
    assert len(frames)==1152 and all(f.endswith(b'</svg>') for f in frames)
    with ThreadPoolExecutor(6) as pool, sp.Popen(['ffmpeg','-v','error','-n','-f','image2pipe','-framerate','24','-vcodec','png','-i','-','-pix_fmt','yuv420p','-c:v','libx264','-crf','18','-movflags','+faststart',sys.argv[2]],stdin=sp.PIPE) as ff:
        for png in pool.map(raster,frames):
            ff.stdin.write(png)
        ff.stdin.close()
        assert ff.wait()==0
