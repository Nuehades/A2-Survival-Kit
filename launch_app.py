import os
import subprocess
import sys
import time

os.chdir(r'c:\Users\h\FlyRank Proj\A2-survival-kit')
venv_python = r'c:\Users\h\FlyRank Proj\A2-survival-kit\.venv\Scripts\python.exe'
proc = subprocess.Popen(
    [venv_python, '-m', 'uvicorn', 'survival_kit:app', '--host', '127.0.0.1', '--port', '8004'],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
)
print('pid', proc.pid)
time.sleep(5)
print(proc.stdout.read(2000))
