#!/usr/bin/env python3

import subprocess, sys

dev = False
try:
    if sys.argv[1] == "--dev":
        dev = True
except: pass

try:    file = str(sys.argv[2])
except: file = "./dist/SleekCordDev.theme.css"

main = subprocess.run(["sass", "./src/import.scss", "./dist/import.css"], capture_output=True, text=True, check=False).stderr
extra = subprocess.run(["sass", "./src/main/easterEggs.scss", "./dist/easterEggs.css"], capture_output=True, text=True, check=False).stderr

if dev:
    derr = subprocess.run(["sass", "./src/dev.scss", file], capture_output=True, text=True, check=False).stderr
else: derr = ''

err = [main, extra, derr]
for i in err: print(i)
