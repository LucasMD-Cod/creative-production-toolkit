#!/usr/bin/env python3
"""FFmpeg-backed media QA helper.
Commands: probe INPUT; frames INPUT --out DIR; contact-sheet INPUT --out FILE;
compare REFERENCE CANDIDATE. Requires ffmpeg and ffprobe on PATH.
"""
from __future__ import annotations
import argparse, json, shutil, subprocess
from pathlib import Path

def require(binary):
    found = shutil.which(binary)
    if not found: raise SystemExit(f"Required executable not found on PATH: {binary}")
    return found

def run(args):
    proc = subprocess.run(args, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode: raise SystemExit(proc.stderr.strip() or f"Command failed: {args}")
    return proc.stdout

def probe(path):
    require("ffprobe")
    if not path.is_file(): raise SystemExit(f"Input file does not exist: {path}")
    data = json.loads(run(["ffprobe","-v","error","-show_format","-show_streams","-of","json",str(path)]))
    fmt, streams = data.get("format",{}), data.get("streams",[])
    video = next((s for s in streams if s.get("codec_type")=="video"),{})
    audio = next((s for s in streams if s.get("codec_type")=="audio"),{})
    return {"file":str(path.resolve()),"format":fmt.get("format_name"),
      "duration_seconds":float(fmt["duration"]) if fmt.get("duration") else None,
      "size_bytes":int(fmt["size"]) if fmt.get("size") else path.stat().st_size,
      "video":{k:video.get(k) for k in ("codec_name","width","height","r_frame_rate","avg_frame_rate","pix_fmt")},
      "audio":{k:audio.get(k) for k in ("codec_name","sample_rate","channels","channel_layout")}}

def extract_frames(a):
    require("ffmpeg"); a.out.mkdir(parents=True,exist_ok=True)
    pattern=a.out/"frame_%06d.png"
    run(["ffmpeg","-hide_banner","-loglevel","error","-i",str(a.input),
      "-vf",f"fps={a.fps},scale='min({a.width},iw)':-2","-vsync","0",str(pattern)])
    print(json.dumps({"output":str(a.out.resolve()),"frames":len(list(a.out.glob("frame_*.png")))},indent=2))

def contact_sheet(a):
    require("ffmpeg"); a.out.parent.mkdir(parents=True,exist_ok=True)
    duration=probe(a.input)["duration_seconds"]
    if not duration or duration<=0: raise SystemExit("Could not determine media duration.")
    cols=min(6,a.count); rows=(a.count+cols-1)//cols
    vf=f"fps={a.count/duration},scale={a.width}:-2,tile={cols}x{rows}:padding=12:margin=12"
    run(["ffmpeg","-hide_banner","-loglevel","error","-i",str(a.input),"-vf",vf,"-frames:v","1",str(a.out)])
    print(str(a.out.resolve()))

def compare(a):
    require("ffmpeg")
    p=subprocess.run(["ffmpeg","-hide_banner","-i",str(a.reference),"-i",str(a.candidate),
      "-lavfi","ssim","-f","null","-"],text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if p.returncode: raise SystemExit(p.stderr.strip())
    lines=[x.strip() for x in p.stderr.splitlines() if "SSIM" in x]
    print("\n".join(lines) if lines else "FFmpeg completed; no SSIM summary was emitted.")

def main():
    parser=argparse.ArgumentParser(description=__doc__); sub=parser.add_subparsers(dest="command",required=True)
    p=sub.add_parser("probe"); p.add_argument("input",type=Path); p.set_defaults(func=lambda a:print(json.dumps(probe(a.input),indent=2)))
    p=sub.add_parser("frames"); p.add_argument("input",type=Path); p.add_argument("--out",type=Path,required=True); p.add_argument("--fps",type=float,default=2); p.add_argument("--width",type=int,default=960); p.set_defaults(func=extract_frames)
    p=sub.add_parser("contact-sheet"); p.add_argument("input",type=Path); p.add_argument("--out",type=Path,required=True); p.add_argument("--count",type=int,default=24); p.add_argument("--width",type=int,default=320); p.set_defaults(func=contact_sheet)
    p=sub.add_parser("compare"); p.add_argument("reference",type=Path); p.add_argument("candidate",type=Path); p.set_defaults(func=compare)
    a=parser.parse_args()
    if hasattr(a,"input") and not a.input.is_file(): raise SystemExit(f"Input file does not exist: {a.input}")
    if a.command=="compare" and (not a.reference.is_file() or not a.candidate.is_file()): raise SystemExit("Both videos must exist.")
    if a.command=="frames" and (a.fps<=0 or a.width<=0): raise SystemExit("--fps and --width must be positive.")
    if a.command=="contact-sheet" and (a.count<=0 or a.width<=0): raise SystemExit("--count and --width must be positive.")
    a.func(a)
if __name__=="__main__": main()
