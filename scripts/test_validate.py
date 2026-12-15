#!/usr/bin/env python3
"""Self-test for validate.py's scan scope: run it in throwaway git repos and check what it flags.

Run from anywhere:  python3 scripts/test_validate.py
"""
import os, shutil, subprocess, sys, tempfile, uuid

VALIDATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "validate.py")
TERM = "Zorblaxian"  # made-up private term, only ever written to a throwaway denylist


def git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@users.noreply.github.com", *args],
                   cwd=cwd, check=True, capture_output=True)


def write(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def run(root):
    r = subprocess.run([sys.executable, os.path.join(root, "scripts", "validate.py")], cwd=root, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    main = os.path.join(tmp, "main")
    os.makedirs(os.path.join(main, "scripts"))
    shutil.copy(VALIDATE, os.path.join(main, "scripts", "validate.py"))
    write(main, ".gitignore", "ignored/\n.leak-denylist.local\n")
    write(main, "plugins/.keep", "")  # validate.py lists plugins/
    write(main, "clean.md", "nothing to see\n")
    git(main, "init", "-q", "-b", "main")
    git(main, "add", ".")
    git(main, "commit", "-q", "-m", "init")
    leak = f"id {uuid.uuid4()}\n"  # a GUID, built at run time so this file holds none

    write(main, "ignored/notes.md", leak)
    code, out = run(main)
    assert code == 0 and "ignored/" not in out, f"git-ignored files must not be scanned:\n{out}"

    write(main, "new.md", leak)
    code, out = run(main)
    assert code == 1 and "new.md" in out, f"untracked files that git does not ignore must be scanned:\n{out}"
    os.remove(os.path.join(main, "new.md"))

    write(main, ".leak-denylist.local", TERM + "\n")
    wt = os.path.join(tmp, "wt")
    git(main, "worktree", "add", "-q", wt)
    write(wt, "page.md", f"made by {TERM}\n")
    code, out = run(wt)
    assert code == 1 and "page.md" in out and "private term" in out, f"a worktree must use the main checkout's denylist:\n{out}"

    plain = os.path.join(tmp, "plain")  # not a git checkout, like a downloaded archive
    os.makedirs(os.path.join(plain, "scripts"))
    shutil.copy(VALIDATE, os.path.join(plain, "scripts", "validate.py"))
    write(plain, "plugins/.keep", "")
    write(plain, "notes.md", leak)
    code, out = run(plain)
    assert code == 1 and "notes.md" in out, f"outside a git checkout every file on disk must be scanned:\n{out}"

print("validate.py scan-scope self-test: OK")
