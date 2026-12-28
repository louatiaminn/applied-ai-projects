import pathlib, subprocess, sys
root=pathlib.Path(__file__).parent
failed=[]
for d in sorted(p for p in root.iterdir() if p.is_dir()):
    r=subprocess.run([sys.executable,'test_demo.py'],cwd=d,capture_output=True,text=True)
    print(d.name, r.stdout.strip(), r.stderr.strip())
    if r.returncode: failed.append(d.name)
raise SystemExit(1 if failed else 0)
