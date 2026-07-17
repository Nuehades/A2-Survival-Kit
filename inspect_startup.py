import os
import subprocess
import sys
import time

os.chdir(r'c:\Users\h\FlyRank Proj\A2-survival-kit')
proc = subprocess.Popen(
    [sys.executable, '-m', 'uvicorn', 'survival_kit:app', '--host', '127.0.0.1', '--port', '8004'],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
)
for _ in range(20):
    line = proc.stdout.readline()
    if line:
        print(line.rstrip())
    else:
        time.sleep(0.5)
