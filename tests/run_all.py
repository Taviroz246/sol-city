"""Runs every browser test. Needs: pip install playwright pillow && playwright install chromium
A test passes when it exits 0 and prints no page errors; read its output for the details."""
import pathlib,subprocess,sys,tempfile
bad=0
for t in sorted(pathlib.Path(__file__).parent.glob('test_*.py')):
    with tempfile.TemporaryDirectory() as d:
        r=subprocess.run([sys.executable,str(t)],cwd=d,capture_output=True,text=True,timeout=300)
    ok=r.returncode==0;bad+=not ok
    print('ok  ' if ok else 'FAIL',t.name,'' if ok else r.stderr[-400:],flush=True)
sys.exit(bad>0)
