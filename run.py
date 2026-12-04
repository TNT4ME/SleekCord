#!/usr/bin/env python3

import subprocess, sys

try:
    if sys.argv[1] == "--dev":
        dev = True
    file = str(sys.argv[2])
except:
    dev = False
    file = "./dist/SleekCordDev.theme.css"

subprocess.run(["sass", "./src/import.scss", "./dist/import.css"], capture_output=True, text=True, check=True)
subprocess.run(["sass", "./src/main/easterEggs.scss", "./dist/easterEggs.css"], capture_output=True, text=True, check=True)

if dev:
    subprocess.run(["sass", "./src/dev.scss", file], capture_output=True, text=True, check=True)
