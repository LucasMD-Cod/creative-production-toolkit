#!/usr/bin/env python3
"""Report availability of common creative-production runtimes and tools."""
import json, shutil, subprocess
COMMANDS={"python":["python","--version"],"node":["node","--version"],"npm":["npm","--version"],"npx":["npx","--version"],"ffmpeg":["ffmpeg","-version"],"ffprobe":["ffprobe","-version"],"blender":["blender","--version"],"manim":["manim","--version"]}
def main():
 report={}
 for name,cmd in COMMANDS.items():
  path=shutil.which(cmd[0])
  if not path: report[name]={"available":False}; continue
  try:
   p=subprocess.run(cmd,capture_output=True,text=True,timeout=10)
   lines=(p.stdout or p.stderr).splitlines()
   report[name]={"available":p.returncode==0,"path":path,"version":lines[0] if lines else "version unavailable"}
  except (OSError,subprocess.TimeoutExpired) as exc: report[name]={"available":False,"path":path,"error":str(exc)}
 print(json.dumps(report,indent=2))
 missing=[n for n,v in report.items() if not v["available"]]
 print("\nMissing (not required by every workflow): "+(", ".join(missing) if missing else "none"))
if __name__=="__main__": main()
