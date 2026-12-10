#!/usr/bin/env python3
"""One-click: open VS Code (current folder if you are inside a project)."""
import os
import shutil
import subprocess
import sys


def vscode_exe():
    for base in (
        r'%LocalAppData%\Programs\Microsoft VS Code\Code.exe',
        r'%ProgramFiles%\Microsoft VS Code\Code.exe',
        r'%ProgramFiles(x86)%\Microsoft VS Code\Code.exe',
    ):
        path = os.path.expandvars(base)
        if os.path.exists(path):
            return path
    return shutil.which('code') or shutil.which('code.cmd')


def main():
    exe = vscode_exe()
    if not exe:
        print('VS Code not found. Install it or add `code` to PATH.')
        sys.exit(1)
    cwd = os.getcwd()
    marker = os.path.join(cwd, '.git')
    if os.path.exists(marker):
        print('Opening VS Code with project:', cwd)
        subprocess.Popen([exe, cwd])
    else:
        print('Opening VS Code (no project detected here).')
        subprocess.Popen([exe])


if __name__ == '__main__':
    main()
