#!/usr/bin/env python3
"""Render a cinematic vertical reel from individually licensed Pexels clips."""
from __future__ import annotations
import math, subprocess, tempfile, wave
from pathlib import Path
import array

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "examples/remotion-motion-demo/renders/real-estate-film.mp4"
ASSETS = [
    ("exterior", "https://videos.pexels.com/video-files/40807486/17436251_2560_1440_30fps.mp4", 5.0, "A VISITA\nCOMEÇA ANTES."),
    ("interior", "https://videos.pexels.com/video-files/40807458/17436300_2560_1440_30fps.mp4", 5.0, "O PRIMEIRO OLHAR\nJÁ CRIA DESEJO."),
    ("details", "https://videos.pexels.com/video-files/38675643/16428570_2560_1440_30fps.mp4", 6.0, "CADA DETALHE\nCONTA UMA HISTÓRIA."),
    ("balcony", "https://videos.pexels.com/video-files/40807485/17436292_2560_1440_30fps.mp4", 6.0, "SEU IMÓVEL.\nMELHOR APRESENTADO."),
]
RATE = 48000
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def run(args):
    subprocess.run(args, check=True)

def make_score(path, seconds):
    n = int(RATE * seconds)
    chords = [
        ([73.42,110.0,146.83,220.0],0.0,5.5),
        ([58.27,87.31,116.54,174.61],5.5,11.0),
        ([87.31,130.81,174.61,261.63],11.0,16.5),
        ([65.41,98.0,130.81,196.0],16.5,seconds),
    ]
    notes = [(146.83,1.2),(220.0,2.5),(174.61,4.2),(196.0,6.3),(261.63,7.7),
             (220.0,9.3),(196.0,11.5),(293.66,13.0),(261.63,14.7),(220.0,16.8),
             (293.66,18.1),(261.63,19.6)]
    hits = [0.0,5.35,10.85,16.35,21.2]
    pcm = array.array("h")
    for i in range(n):
        t = i / RATE
        env = min(1.0,t/1.4) * min(1.0,max(0.0,(seconds-t)/1.2))
        s = 0.0
        for freqs,start,end in chords:
            if start <= t < end:
                local=t-start
                attack=min(1.0,local/1.1)
                release=min(1.0,(end-t)/1.0)
                for j,f in enumerate(freqs):
                    phase=2*math.pi*f*t
                    s += (0.055/(1+j*0.45))*(math.sin(phase)+0.22*math.sin(2*phase))*attack*release
        for f,start in notes:
            dt=t-start
            if 0 <= dt < 1.7:
                e=math.exp(-dt*2.8)
                s += 0.11*e*(math.sin(2*math.pi*f*dt)+0.22*math.sin(2*math.pi*f*2.01*dt))
        for start in hits:
            dt=t-start
            if 0 <= dt < 1.0:
                s += 0.17*math.exp(-dt*6.0)*math.sin(2*math.pi*(48+18*math.exp(-dt*8))*dt)
                s += 0.025*math.exp(-dt*11.0)*math.sin(2*math.pi*140*dt)
        left=max(-0.92,min(0.92,s*env))
        right=max(-0.92,min(0.92,s*env*0.97+0.008*math.sin(2*math.pi*0.17*t)))
        pcm.extend((int(left*32767),int(right*32767)))
    with wave.open(str(path),"wb") as wav:
        wav.setnchannels(2); wav.setsampwidth(2); wav.setframerate(RATE)
        wav.writeframes(pcm.tobytes())

def main():
    OUT.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="cp-film-") as tmp:
        work=Path(tmp); parts=[]
        for idx,(name,url,duration,title) in enumerate(ASSETS,1):
            source=work/f"{name}.mp4"
            run(["curl","--fail","--location","--retry","3","--retry-delay","2",
                 "--user-agent","CreativeProductionPortfolio/1.0",url,"-o",str(source)])
            if source.stat().st_size < 100_000:
                raise RuntimeError(f"Source {name} downloaded unexpectedly small")
            title_lines=title.splitlines()
            if len(title_lines) != 2:
                raise RuntimeError(f"Expected exactly two title lines for {name}")
            title_files=[]
            for line_no,line in enumerate(title_lines,1):
                title_file=work/f"title-{idx}-{line_no}.txt"
                title_file.write_text(line,encoding="utf-8")
                title_files.append(title_file)
            part=work/f"part-{idx}.mp4"
            vf=(
                "scale=1080:1920:force_original_aspect_ratio=increase,"
                "crop=1080:1920:(in_w-out_w)/2:(in_h-out_h)/2,"
                "setsar=1,eq=contrast=1.08:saturation=0.88:brightness=-0.018,"
                "colorbalance=rs=0.025:gs=0.018:bs=-0.008,"
                "drawbox=x=0:y=0:w=iw:h=ih:color=black@0.12:t=fill,"
                "drawbox=x=80:y=h*0.64:w=w-160:h=240:color=black@0.22:t=fill,"
                f"drawtext=fontfile={BOLD}:textfile={title_files[0]}:reload=0:"
                "fontcolor=white:fontsize=78:borderw=2:bordercolor=black@0.45:"
                "x=(w-text_w)/2:y=h*0.66,"
                f"drawtext=fontfile={BOLD}:textfile={title_files[1]}:reload=0:"
                "fontcolor=white:fontsize=78:borderw=2:bordercolor=black@0.45:"
                "x=(w-text_w)/2:y=h*0.715,"
                f"drawtext=fontfile={FONT}:text='CREATIVE PRODUCTION  /  IMÓVEIS':"
                "fontcolor=0xC8F078:fontsize=22:"
                "x=(w-text_w)/2:y=h*0.91"
            )
            if idx == 4:
                vf += (
                    f",drawtext=fontfile={BOLD}:text='PEÇA SEU VÍDEO':"
                    "fontcolor=0x101714:fontsize=28:box=1:boxcolor=0xC8F078:"
                    "boxborderw=22:x=(w-text_w)/2:y=h*0.82"
                )
            run(["ffmpeg","-y","-ss","0.3","-i",str(source),"-t",str(duration),
                 "-vf",vf,"-an","-r","30","-c:v","libx264","-preset","fast",
                 "-crf","17","-pix_fmt","yuv420p","-movflags","+faststart",str(part)])
            parts.append(part)
        concat=work/"concat.txt"
        concat.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts),encoding="utf-8")
        silent=work/"picture.mp4"
        run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(concat),"-c","copy",str(silent)])
        score=work/"original-score.wav"
        make_score(score,sum(x[2] for x in ASSETS))
        run(["ffmpeg","-y","-i",str(silent),"-i",str(score),
             "-filter_complex","[1:a]lowpass=f=12000,volume=0.82,afade=t=in:st=0:d=1.5,afade=t=out:st=20:d=2[a]",
             "-map","0:v:0","-map","[a]","-c:v","copy","-c:a","aac","-b:a","256k",
             "-shortest","-movflags","+faststart",str(OUT)])
    run(["ffprobe","-v","error","-show_entries","stream=codec_name,width,height,r_frame_rate",
         "-show_entries","format=duration","-of","default=noprint_wrappers=1",str(OUT)])
    print(f"Rendered {OUT} ({OUT.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
